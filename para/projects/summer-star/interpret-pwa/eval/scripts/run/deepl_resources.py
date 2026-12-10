"""DeepL 사전 자원 — spoken terms 모음 · glossary(v3 다국어)를 API 로 만들고 내용 해시로 재사용한다.

근거 문서(2026-12-10 DeepL 문서 MCP):
- POST /v3/spoken-terms {name, term_lists:[{lang, entries}]} → spoken_terms_id (201) · GET /v3/spoken-terms/{id}
  entries = 줄바꿈 목록 · 총 300자 · 대소문자 구분 중복 · 빈 줄 · 앞뒤 공백 · 제어문자 금지
  (/api-reference/spoken-terms/create-spoken-terms-collection)
- POST /v3/glossaries {name, dictionaries:[{source_lang, target_lang, entries, entries_format: tsv}]} → glossary_id (201)
  · GET /v3/glossaries/{id} (/api-reference/multilingual-glossaries/create-a-glossary · retrieve-glossary-details)
- Voice 세션: spoken_terms_id · glossary_ids (/api-reference/voice/request-session) · /v2/translate: glossary_id
기록: eval/tuning/deepl-resources.json — {spoken_terms|glossaries: {해시: {id, name, lang…, entries, created_at, verified_at}}}.
키는 기록하지 않는다. 같은 해시가 있으면 GET 으로 살아 있는지만 보고 재사용(없으면 다시 만든다).
dry-run 은 API 를 부르지 않고 fake id 를 돌려주며 파일에 쓰지 않는다.
"""

import datetime as dt
import json
import threading
import urllib.error
import urllib.request

from common import jsonl
from common.paths import EVAL

PATH = EVAL / "tuning" / "deepl-resources.json"
_LOCK = threading.Lock()


class ResourceError(RuntimeError):
    pass


def _now() -> str:
    return dt.datetime.now(dt.UTC).isoformat(timespec="seconds")


def _req(method: str, url: str, key: str, body: dict | None = None) -> tuple[int, dict]:
    headers = {"Authorization": f"DeepL-Auth-Key {key}"}
    data = None
    if body is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(body, ensure_ascii=False).encode()
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read()
            return resp.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        try:
            msg = json.loads(exc.read() or b"{}")
        except Exception:  # noqa: BLE001
            msg = {}
        return exc.code, {"message": str(msg.get("message", ""))[:300], "detail": str(msg.get("detail", ""))[:300]}


def load() -> dict:
    return jsonl.load_json(PATH, {"_doc": "DeepL 사전 자원 — 실행기(run/deepl_resources.py)가 내용 해시로 만들고 재사용. 키 없음.",
                                  "spoken_terms": {}, "glossaries": {}})


def _save(value: dict) -> None:
    jsonl.save_json(PATH, value)


def ensure_spoken_terms(conf: dict, key: str, sp: dict, label: str, dry_run: bool) -> dict:
    """sp = conditions.spoken_terms(…) → {id, reused, …}."""
    if not sp["entries"]:
        return {"id": None, "note": "spoken terms 비어 있음 — 세션에 안 넣음"}
    if dry_run:
        return {"id": f"fake-spoken-{sp['hash'][:12]}", "reused": False, "dry_run": True}
    with _LOCK:
        store = load()
        hit = store["spoken_terms"].get(sp["hash"])
        if hit:
            code, _ = _req("GET", f"{conf['spoken_terms_url']}/{hit['id']}", key)
            if code == 200:
                hit["verified_at"] = _now()
                _save(store)
                return {"id": hit["id"], "reused": True}
        name = f"tongky-eval {label} {sp['hash'][:12]}"
        code, body = _req("POST", conf["spoken_terms_url"], key,
                          {"name": name, "term_lists": [{"lang": sp["lang"], "entries": "\n".join(sp["entries"])}]})
        if code not in (200, 201) or not body.get("spoken_terms_id"):
            raise ResourceError(f"spoken terms 만들기 실패 HTTP {code}: {body.get('message')} {body.get('detail', '')}".strip())
        store["spoken_terms"][sp["hash"]] = {
            "id": body["spoken_terms_id"], "name": name, "lang": sp["lang"], "entries": len(sp["entries"]),
            "chars": sp["chars"], "for": label, "term_lists": body.get("term_lists"), "created_at": _now()}
        _save(store)
        return {"id": body["spoken_terms_id"], "reused": False}


def ensure_glossary(conf: dict, key: str, gl: dict | None, label: str, dry_run: bool) -> dict:
    if gl is None:
        return {"id": None, "note": "glossary 불가(th · yue — 문서) — 없이"}
    if not gl["entries"]:
        return {"id": None, "note": "glossary 항목 없음"}
    if dry_run:
        return {"id": f"fake-glossary-{gl['hash'][:12]}", "reused": False, "dry_run": True}
    with _LOCK:
        store = load()
        hit = store["glossaries"].get(gl["hash"])
        if hit:
            code, _ = _req("GET", f"{conf['glossary_url']}/{hit['id']}", key)
            if code == 200:
                hit["verified_at"] = _now()
                _save(store)
                return {"id": hit["id"], "reused": True}
        name = f"tongky-eval {label} {gl['hash'][:12]}"
        tsv = "\n".join(f"{s}\t{t}" for s, t in gl["entries"])
        code, body = _req("POST", conf["glossary_url"], key, {"name": name, "dictionaries": [
            {"source_lang": gl["source_lang"], "target_lang": gl["target_lang"], "entries": tsv, "entries_format": "tsv"}]})
        if code not in (200, 201) or not body.get("glossary_id"):
            raise ResourceError(f"glossary 만들기 실패 HTTP {code}: {body.get('message')} {body.get('detail', '')}".strip())
        store["glossaries"][gl["hash"]] = {
            "id": body["glossary_id"], "name": name, "source_lang": gl["source_lang"], "target_lang": gl["target_lang"],
            "entries": len(gl["entries"]), "for": label, "created_at": _now(),
            "dictionaries": [{k: v for k, v in d.items() if k != "entries"} for d in body.get("dictionaries") or []]}
        _save(store)
        return {"id": body["glossary_id"], "reused": False}
