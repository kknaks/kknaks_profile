"""실행기 진입점.  사용: cd eval/scripts && .venv/bin/python -m run --help"""

import argparse
import asyncio
import datetime as dt
import sys

from dataclasses import dataclass

from common import config, data, env, jsonl
from common.paths import EVAL, run_dir
from run import audio, conditions as cond_mod, deepl_resources, jobs as jobs_mod, record, usage
from run.engines import ENGINE_NAMES, Unsupported, create
from run.stream import EngineRun, run_sentence


@dataclass
class Unit:
    """기록지 칸 하나. 1차 = 엔진(name = engine = vendor) · 2차 = 조건(name = soniox-3 · engine = 모듈 · cond = 정의)."""
    name: str
    engine: str
    vendor: str
    cond: dict | None = None


class Stop(RuntimeError):
    """조건으로 더 돌릴 수 없는 오류(예: Soniox context 거절) — 기록하고 실행을 멈춘다."""


def parse_args(argv=None):
    p = argparse.ArgumentParser(
        prog="python -m run",
        description="통키 엔진 평가 실행기 — 쌍 하나씩, 같은 문장을 선택된 엔진들에 동시에(각각 새 웹소켓) 실제 말 "
                    "속도로 흘려 넣고 기록지(results/<실행ID>/sheet/<쌍>.jsonl)에 쓴다. 같은 실행ID 로 다시 돌리면 "
                    "끝난 칸은 건너뛰고 오류 칸만 다시 돈다.")
    p.add_argument("--run-id", help="실행ID(결과 폴더 이름). 생략하면 시각으로 만든다. --dry-run 이면 앞에 dry- 를 붙인다")
    p.add_argument("--engines", default=None, help="쉼표 목록 (기본 soniox,gpt,deepl) — 1차(튜닝 끔)")
    p.add_argument("--condition", default=None,
                   help="2차 튜닝 조건 쉼표 목록(eval/tuning/conditions.json — soniox-3,deepl-2,deepl-3). 주면 칸 = 조건 이름 · "
                        "--engines 와 같이 못 씀. 생략 = 1차와 똑같이(튜닝 끔)")
    p.add_argument("--refresh-usage", action="store_true",
                   help="실행 없이 이 실행ID 의 Soniox 요청 단위 사용량(usage logs)만 다시 받아 usage.json 을 고친다(로그가 늦게 올라올 때)")
    p.add_argument("--pairs", default=",".join(data.PAIR_IDS),
                   help="쉼표 목록, 예 ko-zh,zh-Hant-ko (기본 12쌍 전부)")
    p.add_argument("--sentences", help="문장 ID 쉼표 목록(예 F-012,P-032) 또는 숫자 N = 앞에서 N문장(시범)")
    p.add_argument("--parallel", type=int, default=1,
                   help="쌍 안에서 동시에 돌릴 문장 수(기본 1 = 설계 순서). 엔진별 동시 한도는 config.json")
    p.add_argument("--dry-run", action="store_true", help="fake 엔진(네트워크 · 키 없음)으로 끝까지 돈다")
    p.add_argument("--time-scale", type=float, default=1.0, help="(dry-run 전용) 시간 배율 — 시험을 빨리 돌릴 때 0.1 등")
    p.add_argument("--fake-fail", action="append", default=[], metavar="문장:엔진",
                   help="(dry-run 전용) 이 칸을 오류로 흉내(이어 돌리기 시험용)")
    p.add_argument("--fake-rate-limit-once", action="append", default=[], metavar="문장:엔진",
                   help="(dry-run 전용) 이 칸 첫 시도를 429 로 흉내")
    args = p.parse_args(argv)
    if args.condition and args.engines:
        p.error("--condition 과 --engines 는 같이 못 씀(조건이 엔진을 정한다)")
    args.conditions = [c.strip() for c in (args.condition or "").split(",") if c.strip()]
    for c in args.conditions:
        if c not in cond_mod.names():
            p.error(f"알 수 없는 조건: {c} (가능: {', '.join(cond_mod.names())})")
    args.engines = [e.strip() for e in (args.engines or ",".join(ENGINE_NAMES)).split(",") if e.strip()]
    for e in args.engines:
        if e not in ENGINE_NAMES:
            p.error(f"알 수 없는 엔진: {e}")
    if args.refresh_usage and not args.run_id:
        p.error("--refresh-usage 는 --run-id 가 필요")
    args.pairs = [x.strip() for x in args.pairs.split(",") if x.strip()]
    for x in args.pairs:
        if x not in data.PAIR_IDS:
            p.error(f"알 수 없는 쌍: {x}")
    if not args.dry_run and (args.time_scale != 1.0 or args.fake_fail or args.fake_rate_limit_once):
        p.error("--time-scale · --fake-* 는 --dry-run 에서만")
    if not args.run_id:
        args.run_id = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    if args.refresh_usage:
        return args
    if args.dry_run and not args.run_id.startswith("dry-"):
        args.run_id = "dry-" + args.run_id
    args.fake_fail = [tuple(x.split(":", 1)) for x in args.fake_fail]
    args.fake_rate_limit_once = [tuple(x.split(":", 1)) for x in args.fake_rate_limit_once]
    return args


def select_sentences(value):
    if not value:
        return None
    if value.isdigit():
        return [r["id"] for r in data.sentences()["sentences"][: int(value)]]
    return [s.strip() for s in value.split(",") if s.strip()]


def log(msg: str) -> None:
    print(msg, flush=True)


class Runner:
    def __init__(self, args):
        self.args = args
        self.cfg = config.load()
        if args.conditions:
            self.units = []
            for c in args.conditions:
                cond = cond_mod.get(c)
                self.units.append(Unit(c, cond["engine"], cond_mod.vendor(cond), cond))
        else:
            self.units = [Unit(e, e, e) for e in args.engines]
        self.by_name = {u.name: u for u in self.units}
        self.vendors = sorted({u.vendor for u in self.units})
        self.keys = {}
        if not args.dry_run:
            missing = [env.ENGINE_KEYS[v] for v in self.vendors if not env.key_present(v)]
            if missing:
                sys.exit(f"eval/.env 에 키 없음: {', '.join(missing)} (값은 출력하지 않음)")
            self.keys = {v: env.engine_key(v) for v in self.vendors}
        self.sems = {v: asyncio.Semaphore(int(self.cfg["engines"][v]["concurrency"])) for v in self.vendors}
        self.dir = run_dir(args.run_id)
        self.tuning = {}  # (조건, 쌍) → 엔진에 넘기는 값(자원 id 포함)
        self.split = cond_mod.split() if args.conditions else None

    def engine(self, name, job, attempt):
        unit = self.by_name[name]
        if unit.cond:
            tag = usage.condition_tag(self.args.run_id, job.pair, job.sentence_id, unit.name)
        else:
            tag = f"{self.args.run_id}:{job.pair}:{job.sentence_id}"
        kwargs = {"key": self.keys.get(unit.vendor), "run_tag": tag}
        if unit.cond:
            kwargs["tuning"] = self.tuning.get((unit.name, job.pair))
        if self.args.dry_run:
            kwargs.update(answer=job.answer, source_text=job.source_text, sentence_id=job.sentence_id,
                          fail=self.args.fake_fail, rate_limit_once=self.args.fake_rate_limit_once,
                          attempt=attempt, time_scale=self.args.time_scale)
        return create(unit.engine, dry_run=self.args.dry_run, unit=unit.name, **kwargs)

    # 2차 조건 값 ------------------------------------------------------------
    def prepare_tuning(self, pair):
        """쌍 하나 시작 전 — 조건마다 엔진 형식 값을 뽑고(DeepL 은 자원 id 까지) 결과 폴더에 그대로 남긴다."""
        out = {}
        for u in self.units:
            if not u.cond or cond_mod.unsupported(u.cond, pair):
                continue
            v = cond_mod.values(u.name, pair)
            if u.vendor == "deepl":
                conf = self.cfg["engines"]["deepl"]
                label = f"{u.name} {pair}"
                sp = deepl_resources.ensure_spoken_terms(conf, self.keys.get("deepl"), v["spoken_terms"], label,
                                                         self.args.dry_run)
                gl = deepl_resources.ensure_glossary(conf, self.keys.get("deepl"), v["glossary"], label,
                                                     self.args.dry_run)
                v["spoken_terms_id"], v["glossary_id"] = sp["id"], gl["id"]
                v["resources"] = {"spoken_terms": sp, "glossary": gl}
            self.tuning[(u.name, pair)] = v
            jsonl.save_json(self.dir / "conditions" / u.name / f"{pair}.json", v)
            out[u.name] = {**cond_mod.summary(v), "values_file": f"conditions/{u.name}/{pair}.json",
                           **({"resources": v["resources"]} if "resources" in v else {})}
            log(f"  [{pair}] {u.name} 값 — " + _brief(out[u.name]))
        return out

    # run.json ------------------------------------------------------------
    def run_json(self, plan):
        path = self.dir / "run.json"
        value = jsonl.load_json(path) or {
            "run_id": self.args.run_id, "created_at": record.now_iso(), "dry_run": self.args.dry_run,
            "design": "orchestration/work/tongky/eval-plan.html §p3 (평가 계획)",
            "manifest_sha256": data.sha256_file(EVAL / "audio" / "manifest.json"),
            "input_sha256": data.input_hashes(),
            "engines": {}, "language_settings": {}, "invocations": [],
        }
        if value.get("dry_run") != self.args.dry_run:
            sys.exit("이 실행ID 는 dry-run 여부가 다릅니다 — 다른 실행ID 를 쓰세요")
        if value["manifest_sha256"] != data.sha256_file(EVAL / "audio" / "manifest.json"):
            sys.exit("manifest 가 이 실행ID 를 만든 때와 다릅니다 — 새 실행ID 로 돌리세요")
        conf = {k: v for k, v in self.cfg.items() if k != "engines"}
        for u in self.units:
            probe = create(u.engine, dry_run=self.args.dry_run, unit=u.name,
                           **({"sentence_id": ""} if self.args.dry_run else {}))
            value["engines"][u.name] = {"model": probe.model(), "audio": probe.audio_kind,
                                        "settings": self.cfg["engines"][u.vendor]}
            if u.cond:
                value["engines"][u.name].update({"engine_module": u.engine, "vendor": u.vendor, "condition": u.cond})
            for pair in plan:
                src, tgt = data.parse_pair(pair)
                try:
                    if u.cond and cond_mod.unsupported(u.cond, pair):
                        raise Unsupported(cond_mod.unsupported(u.cond, pair))
                    probe.check_support(src, tgt)
                    lang = probe.lang_settings(src, tgt)
                except Unsupported as exc:
                    lang = {"unsupported": str(exc)}
                value["language_settings"].setdefault(pair, {})[u.name] = lang
        if self.args.conditions:
            spec = cond_mod.spec()
            value.setdefault("conditions", {})
            value["tuning"] = {"conditions_version": spec["version"], "lexicon": spec["lexicon"],
                               "split": cond_mod.split_version(),
                               "input_sha256": {f"data/{n}": data.sha256_file(EVAL / "data" / n) for n in
                                                ("tuning-conditions.json", "tuning-prompt.json", "tuning-lexicon.json", "split-1.json")}}
        value["run_settings"] = conf
        inv = {"started_at": record.now_iso(), "argv": sys.argv[1:], "engines": [u.name for u in self.units],
               "pairs": plan}
        value["invocations"].append(inv)
        jsonl.save_json(path, value)
        return value, inv, path

    # 한 문장 --------------------------------------------------------------
    async def sentence(self, job, sheet, pending):
        cells = {}
        runs = []
        for name in pending:
            eng = self.engine(name, job, 1)
            try:
                unit = self.by_name[name]
                if unit.cond and cond_mod.unsupported(unit.cond, job.pair):
                    raise Unsupported(cond_mod.unsupported(unit.cond, job.pair))
                eng.check_support(job.src, job.tgt)
            except Unsupported as exc:
                cells[name] = record.unsupported_cell(eng, str(exc))
                continue
            prep = audio.prepare(eng.audio_kind, job.audio_file, job.audio_sha256, job.speech_sec,
                                 self.cfg["chunk_sec"], self.cfg["tail_silence_sec"])
            runs.append(EngineRun(name, eng, prep))
        await self._run(job, runs)
        retry = self.cfg["retry"]
        for r in runs:
            attempt = 1
            while r.status == "rate_limited" and attempt < retry["max_attempts"]:
                wait = min(retry["max_wait_sec"], retry["base_wait_sec"] * 2 ** (attempt - 1))
                log(f"  429 {job.pair} {job.sentence_id} {r.name} — {wait}s 기다렸다 다시({attempt + 1})")
                await asyncio.sleep(wait * (self.args.time_scale if self.args.dry_run else 1))
                attempt += 1
                again = EngineRun(r.name, self.engine(r.name, job, attempt), r.prepared, attempt=attempt)
                await self._run(job, [again])
                r.__dict__.update(again.__dict__)
            cells[r.name] = record.cell_from_run(r, job, r.engine, job.src, job.tgt)
        sheet.put(job, cells, split=self.split.get(job.sentence_id) if self.split else None)
        status = " ".join(f"{k}={v['status']}" for k, v in sorted(cells.items()))
        log(f"  {job.pair} {job.sentence_id} {status}")
        fatal = [r for r in runs if getattr(r, "fatal", False)]
        if fatal:
            raise Stop(f"{job.pair} {job.sentence_id} " + " · ".join(f"{r.name}: {r.error}" for r in fatal))
        return cells

    async def _run(self, job, runs):
        if not runs:
            return
        for r in runs:
            await self.sems[self.by_name[r.name].vendor].acquire()
        try:
            def raw(run, row):
                jsonl.append(record.raw_path(self.args.run_id, job.pair, run.name),
                             {"sentence_id": job.sentence_id, "attempt": run.attempt, **row})
            await run_sentence(runs, job.src, job.tgt, chunk_sec=self.cfg["chunk_sec"],
                               receive_timeout=self.cfg["receive_timeout_sec"],
                               connect_timeout=self.cfg["connect_timeout_sec"],
                               time_scale=self.args.time_scale if self.args.dry_run else 1.0, raw=raw)
        finally:
            for r in runs:
                self.sems[self.by_name[r.name].vendor].release()

    # 쌍 하나 --------------------------------------------------------------
    async def pair(self, pair, pair_jobs, use):
        sheet = record.Sheet(self.args.run_id, pair, [j.sentence_id for j in pair_jobs])
        todo = [(j, [u.name for u in self.units if not sheet.engine_done(j.sentence_id, u.name)]) for j in pair_jobs]
        todo = [(j, p) for j, p in todo if p]
        skipped = len(pair_jobs) - len(todo)
        log(f"[{pair}] 문장 {len(pair_jobs)} · 할 것 {len(todo)} · 건너뜀 {skipped}")
        if not todo:
            return
        engines_run = sorted({e for _, p in todo for e in p})
        if self.args.conditions:
            return await self._pair_tuned(pair, sheet, todo, engines_run, use)
        start = dt.datetime.now(dt.UTC)
        entries = use["pairs"].setdefault(pair, {})
        for e in engines_run:
            entry = entries.setdefault(e, {"manual_actual_cost_usd": None})
            entry.setdefault("snapshots", []).append({"before": self._snap(e, "before", pair, start)})
            entry.setdefault("before", entry["snapshots"][-1]["before"])  # 첫 실행 전 — 이어 돌려도 유지
        usage.save(self.args.run_id, use)

        gate = asyncio.Semaphore(max(1, self.args.parallel))

        async def one(job, pending):
            async with gate:
                await self.sentence(job, sheet, pending)

        await asyncio.gather(*(one(j, p) for j, p in todo))

        for e in engines_run:
            entry = entries[e]
            entry["after"] = self._snap(e, "after", pair, start)
            entry["snapshots"][-1]["after"] = entry["after"]
            cells = [r["engines"].get(e) for r in sheet.rows.values() if r["engines"].get(e)]
            runs = sum(1 for c in cells if c["status"] in ("ok", "error"))
            costs = [c.get("estimated_cost_usd") for c in cells if c["status"] in ("ok", "error")]
            est = None if any(x is None for x in costs) else round(sum(costs), 6)
            usage.finish_pair(entry, e, runs, est)
        usage.save(self.args.run_id, use)

    async def _pair_tuned(self, pair, sheet, todo, units_run, use):
        """2차 — 조건 값 준비 → 문장들 → 요청 단위 실제 비용(Soniox) · 계정 사용량(DeepL, 조건 둘 합)."""
        value = jsonl.load_json(self.dir / "run.json")
        value.setdefault("conditions", {}).setdefault(pair, {}).update(self.prepare_tuning(pair))
        jsonl.save_json(self.dir / "run.json", value)
        start = dt.datetime.now(dt.UTC) - dt.timedelta(seconds=5)
        entries = use["pairs"].setdefault(pair, {})
        vendors = sorted({self.by_name[n].vendor for n in units_run})
        if "deepl" in vendors:
            acc = entries.setdefault("deepl", {"account": True})
            acc.setdefault("snapshots", []).append({"before": self._snap("deepl", "before", pair, start)})
        for n in units_run:
            entries.setdefault(n, {"manual_actual_cost_usd": None, "vendor": self.by_name[n].vendor})
        usage.save(self.args.run_id, use)
        gate = asyncio.Semaphore(max(1, self.args.parallel))
        stop = []

        async def one(job, pending):
            async with gate:
                if stop:
                    return
                try:
                    await self.sentence(job, sheet, pending)
                except Stop as exc:
                    stop.append(str(exc))

        await asyncio.gather(*(one(j, p) for j, p in todo))
        if "deepl" in vendors:
            acc = entries["deepl"]
            acc["snapshots"][-1]["after"] = self._snap("deepl", "after", pair, start)
            usage.finish_deepl_account(acc)
        for n in units_run:
            u = self.by_name[n]
            cells = [r["engines"].get(n) for r in sheet.rows.values() if r["engines"].get(n)]
            done = [c for c in cells if c["status"] in ("ok", "error")]
            costs = [c.get("estimated_cost_usd") for c in done]
            est = None if any(x is None for x in costs) else round(sum(costs), 6)
            reqs, billed = None, None
            if u.vendor == "soniox":
                reqs = await self._soniox_requests(pair, n, start, len(done))
            if u.engine == "deepl3":
                billed = sum(int(c.get("translate_billed_characters") or 0) for c in done)
            usage.finish_condition(entries[n], u.vendor, len(done), est, reqs, billed)
        usage.save(self.args.run_id, use)
        if stop:
            raise Stop(stop[0])

    async def _soniox_requests(self, pair, unit, start, runs):
        """usage logs 는 늦게 올라올 수 있다 — 문장 수가 찰 때까지 config usage_wait_sec 동안 다시 본다."""
        if self.args.dry_run:
            return {}
        conf = self.cfg["engines"]["soniox"]
        wait = float(conf.get("usage_wait_sec", 90))
        t0 = dt.datetime.now(dt.UTC)
        reqs = {}
        while True:
            end = dt.datetime.now(dt.UTC) + dt.timedelta(minutes=1)
            try:
                reqs = await asyncio.to_thread(usage.soniox_requests, conf, self.keys["soniox"], self.args.run_id, pair,
                                               unit, self._run_start(start), end)
            except Exception as exc:  # noqa: BLE001
                log(f"  usage logs 조회 실패: {type(exc).__name__}")
            if len(reqs) >= runs or (dt.datetime.now(dt.UTC) - t0).total_seconds() >= wait:
                return reqs
            await asyncio.sleep(10)

    def _run_start(self, fallback):
        """요청 단위 로그 창의 시작 = 이 실행ID 를 처음 만든 때(이어 돌리기 때 앞 회의 문장도 잡히게) − 5분."""
        created = (jsonl.load_json(self.dir / "run.json") or {}).get("created_at")
        t = dt.datetime.fromisoformat(created) if created else fallback
        return min(t, fallback) - dt.timedelta(minutes=5)

    def _snap(self, engine, when, pair, start):
        return usage.snapshot(engine, when, dry_run=self.args.dry_run, conf=self.cfg["engines"][engine],
                              key=self.keys.get(engine), run_id=self.args.run_id, pair=pair, start=start)

    async def main(self):
        sids = select_sentences(self.args.sentences)
        plan = jobs_mod.build(self.args.pairs, sids)
        value, inv, path = self.run_json(list(plan))
        log(f"실행ID {self.args.run_id} · 칸 {','.join(u.name for u in self.units)} · 쌍 {len(plan)} · "
            f"{'dry-run(fake)' if self.args.dry_run else '실물'} → {self.dir.relative_to(EVAL)}")
        use = usage.load(self.args.run_id)
        try:
            for pair, pair_jobs in plan.items():
                await self.pair(pair, pair_jobs, use)
        except Stop as exc:
            value = jsonl.load_json(path)
            value["invocations"][-1].update({"stopped_at": record.now_iso(), "stopped": str(exc)})
            jsonl.save_json(path, value)
            log(f"멈춤 — {exc}")
            sys.exit(2)
        value = jsonl.load_json(path)
        value["invocations"][-1]["finished_at"] = record.now_iso()
        jsonl.save_json(path, value)
        log("끝")

    def refresh_usage(self):
        """--refresh-usage — 조건 칸 Soniox 요청 단위 사용량을 다시 받는다(실행 없음)."""
        use = usage.load(self.args.run_id)
        value = jsonl.load_json(self.dir / "run.json") or {}
        t = [dt.datetime.fromisoformat(i["started_at"]) for i in value.get("invocations", [])]
        if not t:
            sys.exit("run.json 없음")
        start = min(t) - dt.timedelta(minutes=5)
        end = dt.datetime.now(dt.UTC) + dt.timedelta(minutes=1)
        n = 0
        for pair, entries in use.get("pairs", {}).items():
            for unit, entry in entries.items():
                if entry.get("vendor") != "soniox":
                    continue
                reqs = usage.soniox_requests(self.cfg["engines"]["soniox"], self.keys["soniox"], self.args.run_id, pair,
                                             unit, start, end)
                usage.finish_condition(entry, "soniox", entry.get("runs") or 0, entry.get("estimated_total_usd"), reqs)
                n += 1
        usage.save(self.args.run_id, use)
        log(f"usage.json 다시 받음 — 칸 {n}")


def _brief(summary: dict) -> str:
    if "context_chars" in summary:
        return f"context {summary['context_chars']}자(terms {summary['terms']} · translation_terms {summary['translation_terms']})"
    sp, gl = summary["spoken_terms"], summary["glossary"]
    out = f"spoken terms {sp['lang']} {sp['entries']}개 {sp['chars']}자 id={'있음' if sp.get('id') else '없음'}"
    out += f" · glossary {gl['entries']}줄 id={'있음' if gl.get('id') else '없음'}" if gl else " · glossary 없음"
    return out


def main(argv=None):
    args = parse_args(argv)
    if args.refresh_usage:
        args.conditions = args.conditions or ["soniox-3"]
        Runner(args).refresh_usage()
        return
    asyncio.run(Runner(args).main())


if __name__ == "__main__":
    main()
