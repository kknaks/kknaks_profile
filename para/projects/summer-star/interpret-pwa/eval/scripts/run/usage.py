"""usage — 쌍마다 실행 전후 계정 사용량(설계 「비용」: 응답에 금액이 없음 → 쌍마다 계정 사용량으로 실제 금액).

엔진별 조회 방법(문서):
- soniox: GET https://api.soniox.com/v1/usage-logs(start_time · end_time · cursor) — 요청마다 cost_usd.
  설정에 client_reference_id = "<실행ID>:<쌍>:<문장>" 을 실어 보내므로 그 접두어로 합친다. 「전」 스냅샷은 필요 없지만
  자리를 같은 모양으로 둔다. 문서: https://docs.soniox.com/api-reference/other/get_usage_logs
- deepl: GET https://api.deepl.com/v2/usage — products[].product_type=speechToText 의 api_key_unit_count(분).
  금액은 오지 않는다(단가 문서에 없음) → 분 차이만 기록, 실제 금액은 수동. 문서:
  https://developers.deepl.com/api-reference/usage-and-quota/check-usage-and-limits
- gpt: 조직 사용량/비용 API(/v1/organization/costs · usage)는 admin 키(OPENAI_ADMIN_KEY)가 필요하다(문서
  https://developers.openai.com/api/reference/resources/admin/subresources/organization/subresources/usage) —
  평가는 OPENAI_API_KEY 만 읽으므로 「수동 입력」 칸.
usage.json 은 사람이 수동 칸을 채울 수 있게 둔다: pairs.<쌍>.<엔진>.manual_actual_cost_usd.
"""

import datetime as dt
import json
import urllib.parse
import urllib.request

from common import jsonl
from common.paths import run_dir


def path(run_id: str):
    return run_dir(run_id) / "usage.json"


def load(run_id: str) -> dict:
    return jsonl.load_json(path(run_id), {"pairs": {}, "notes": {
        "soniox": "usage-logs API 로 자동(client_reference_id 접두어 합계)",
        "deepl": "/v2/usage speechToText 분 차이 자동 · 금액은 단가가 없어 수동(manual_actual_cost_usd)",
        "gpt": "조회 API 는 admin 키 필요 → 수동 입력(manual_actual_cost_usd) — 대시보드 Usage 에서 쌍 시간대 금액",
    }})


def save(run_id: str, value: dict) -> None:
    jsonl.save_json(path(run_id), value)


def _get(url: str, headers: dict) -> dict:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read())


def _iso(t: dt.datetime) -> str:
    return t.astimezone(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def soniox_cost(conf: dict, key: str, prefix: str, start: dt.datetime, end: dt.datetime) -> dict:
    total, n, cursor = 0.0, 0, None
    while True:
        q = {"start_time": _iso(start), "end_time": _iso(end), "limit": 1000}
        if cursor:
            q["cursor"] = cursor
        body = _get(f"{conf['usage_url']}?{urllib.parse.urlencode(q)}", {"Authorization": f"Bearer {key}"})
        for row in body.get("usage_logs", []):
            if row.get("client_reference_id", "").startswith(prefix):
                total += float(row.get("cost_usd") or 0)
                n += 1
        cursor = body.get("next_page_cursor")
        if not cursor:
            break
    return {"source": "soniox usage-logs", "requests": n, "cost_usd": round(total, 6)}


def deepl_minutes(conf: dict, key: str) -> dict:
    body = _get(conf["usage_url"], {"Authorization": f"DeepL-Auth-Key {key}"})
    out = {"source": "deepl /v2/usage", "api_key_minutes": None}
    for prod in body.get("products", []) or []:
        if prod.get("product_type") == "speechToText":
            out.update({"api_key_minutes": prod.get("api_key_unit_count"), "account_minutes": prod.get("account_unit_count")})
        elif prod.get("product_type") == "translate":  # 두 단계(deepl-3) /v2/translate 글자 — 문서 products[].billing_unit
            out.update({"api_key_translate_chars": prod.get("api_key_unit_count"),
                        "account_translate_chars": prod.get("account_unit_count")})
    if out["api_key_minutes"] is None:
        out["note"] = "speechToText 항목 없음"
    return out


# --------------------------------------------------------------------------- 2차 조건(요청 단위)
SONIOX_LOG_FIELDS = ("input_text_tokens", "input_audio_tokens", "input_audio_duration_ms", "output_text_tokens",
                     "cost_usd", "input_text_cost_usd", "input_audio_cost_usd", "output_text_cost_usd")


def condition_tag(run_id: str, pair: str, sid: str, unit: str) -> str:
    """2차 client_reference_id · DeepL 보고 태그 = <실행ID>:<쌍>:<문장>:<조건>."""
    return f"{run_id}:{pair}:{sid}:{unit}"


def soniox_requests(conf: dict, key: str, run_id: str, pair: str, unit: str, start: dt.datetime,
                    end: dt.datetime) -> dict:
    """{문장: {requests, cost_usd, input_text_tokens, …}} — client_reference_id 로 문장 · 조건을 잇는다.
    다시 돈 칸(재시도)은 요청이 여럿 → 합친다. 문서: 실패한 요청은 로그에 없다(/guides/usage-logs)."""
    prefix, suffix = f"{run_id}:{pair}:", f":{unit}"
    out, cursor = {}, None
    while True:
        q = {"start_time": _iso(start), "end_time": _iso(end), "limit": 1000}
        if cursor:
            q["cursor"] = cursor
        body = _get(f"{conf['usage_url']}?{urllib.parse.urlencode(q)}", {"Authorization": f"Bearer {key}"})
        for row in body.get("usage_logs", []):
            ref = row.get("client_reference_id", "")
            if not (ref.startswith(prefix) and ref.endswith(suffix)):
                continue
            sid = ref[len(prefix):-len(suffix)]
            e = out.setdefault(sid, {"requests": 0, **{f: 0 for f in SONIOX_LOG_FIELDS}})
            e["requests"] += 1
            for f in SONIOX_LOG_FIELDS:
                v = row.get(f)
                e[f] += float(v) if f.endswith("_usd") else int(v or 0)
        cursor = body.get("next_page_cursor")
        if not cursor:
            break
    for e in out.values():
        for f in SONIOX_LOG_FIELDS:
            if f.endswith("_usd"):
                e[f] = round(e[f], 8)
    return out


def snapshot(engine: str, when: str, *, dry_run: bool, conf: dict, key: str | None, run_id: str, pair: str,
             start: dt.datetime | None = None) -> dict:
    """when = before | after. 실패해도 실행은 멈추지 않는다(오류 문자열만 남김 · 키 · 응답 본문은 남기지 않음)."""
    stamp = {"at": dt.datetime.now(dt.UTC).isoformat(timespec="seconds")}
    if dry_run:
        return {**stamp, "source": "fake", "note": "dry-run — 사용량 조회 안 함"}
    try:
        if engine == "soniox":
            if when == "before":
                return {**stamp, "source": "soniox usage-logs", "note": "요청 단위 로그라 「후」에서 합산"}
            end = dt.datetime.now(dt.UTC) + dt.timedelta(minutes=1)
            return {**stamp, **soniox_cost(conf, key, f"{run_id}:{pair}:", start, end)}
        if engine == "deepl":
            return {**stamp, **deepl_minutes(conf, key)}
        return {**stamp, "source": "manual", "note": "admin 키 필요 — 수동 입력"}
    except Exception as exc:  # noqa: BLE001
        return {**stamp, "error": f"{type(exc).__name__}: 조회 실패(본문 생략)"}


def finish_condition(entry: dict, vendor: str, runs: int, est_total: float | None, requests: dict | None,
                     billed_chars: int | None = None) -> None:
    """2차 조건 칸: Soniox 는 요청 단위 실제 금액 합 · DeepL 은 단가 미정(분 · 글자만 — 쌍 단위 계정 사용량은 pairs.<쌍>.deepl)."""
    entry["runs"] = runs
    entry["estimated_total_usd"] = est_total
    if vendor == "soniox":
        entry["requests"] = requests or {}
        logged = len(entry["requests"])
        entry["logged_sentences"] = logged
        actual = round(sum(r["cost_usd"] for r in entry["requests"].values()), 8) if logged else None
        if logged and logged < runs:
            entry["note"] = f"usage logs 가 {runs}회 중 {logged}문장만 — 늦게 올라오면 `python -m run --run-id … --refresh-usage`"
        entry["actual_cost_usd"] = actual
        entry["actual_complete"] = bool(runs) and logged >= runs
    else:
        entry["actual_cost_usd"] = entry.get("manual_actual_cost_usd")
        entry["price_note"] = "단가 미정 — DeepL Voice 분당 단가 문서에 없음 · 계정 분/글자 차이는 pairs.<쌍>.deepl(조건 둘이 같은 키 동시라 나눌 수 없음)"
        if billed_chars is not None:
            entry["translate_billed_characters"] = billed_chars
    a = entry["actual_cost_usd"]
    entry["actual_cost_per_run_usd"] = round(a / runs, 8) if a is not None and runs else None


def finish_deepl_account(entry: dict) -> None:
    """2차 — 쌍 하나 동안 DeepL 계정(키) 사용량 차이. deepl-2 · deepl-3 이 같은 키로 동시에 돌므로 둘의 합이다."""
    def delta(field):
        ds = []
        for snap in entry.get("snapshots") or []:
            b = (snap.get("before") or {}).get(field)
            a = (snap.get("after") or {}).get(field)
            if isinstance(a, (int, float)) and isinstance(b, (int, float)):
                ds.append(a - b)
        return sum(ds) if ds else None
    entry["minutes_delta"] = delta("api_key_minutes")
    entry["translate_chars_delta"] = delta("api_key_translate_chars")
    entry["note"] = "deepl-2 · deepl-3 합(같은 키 · 같은 시간) — 조건별로 못 나눔. 분 = 기간 합계 올림 숫자(문서). 단가 미정"


def finish_pair(entry: dict, engine: str, runs: int, est_total: float | None) -> None:
    """후 스냅샷이 들어온 뒤 실제 금액 · 실제 회당 비용(있으면)을 계산한다."""
    entry["runs"] = runs
    entry["estimated_total_usd"] = est_total
    actual = entry.get("manual_actual_cost_usd")
    after = entry.get("after") or {}
    if actual is None and engine == "soniox" and "cost_usd" in after:
        actual = after["cost_usd"]
    if engine == "deepl":
        # 이어 돌리기마다 snapshots 에 (전, 후) 짝이 쌓인다 — 짝마다 차이를 더한다(첫 「전」이 실패해도 뒤 짝은 센다).
        deltas = []
        for snap in entry.get("snapshots") or []:
            b = (snap.get("before") or {}).get("api_key_minutes")
            a = (snap.get("after") or {}).get("api_key_minutes")
            if isinstance(a, (int, float)) and isinstance(b, (int, float)):
                deltas.append(a - b)
        entry["minutes_delta"] = sum(deltas) if deltas else None
    entry["actual_cost_usd"] = actual
    entry["actual_cost_per_run_usd"] = round(actual / runs, 6) if actual is not None and runs else None
