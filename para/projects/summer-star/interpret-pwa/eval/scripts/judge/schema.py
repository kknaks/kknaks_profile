"""워커 출력 JSON 스키마(한 곳) — split 이 지시문에 싣고 merge 가 검사한다."""

MEANING = ("맞음", "부분", "틀림")
YES_NO = ("있음", "없음")

OUTPUT_SCHEMA = {
    "type": "object",
    "required": ["batch", "items"],
    "properties": {
        "batch": {"type": "string", "description": "입력 파일의 batch 값 그대로"},
        "items": {
            "type": "array",
            "description": "입력의 판정 대상(sentence_id × engine) 하나에 정확히 하나",
            "items": {
                "type": "object",
                "required": ["sentence_id", "engine", "meaning", "negation", "omission", "addition"],
                "properties": {
                    "sentence_id": {"type": "string"},
                    "engine": {"type": "string"},
                    "meaning": {"type": "object", "required": ["verdict", "reason"],
                                "properties": {"verdict": {"enum": list(MEANING)}, "reason": {"type": "string"}}},
                    "negation": {"$ref": "#/$defs/flag"},
                    "omission": {"$ref": "#/$defs/flag"},
                    "addition": {"$ref": "#/$defs/flag"},
                },
            },
        },
    },
    "$defs": {
        "flag": {"type": "object", "required": ["verdict", "where", "reason"],
                 "properties": {"verdict": {"enum": list(YES_NO)},
                                "where": {"type": ["string", "null"], "description": "있음이면 어느 부분(원문/정답 인용), 없음이면 null"},
                                "reason": {"type": "string"}}},
    },
}


def validate_item(item: dict) -> list[str]:
    errs = []
    for f in ("sentence_id", "engine"):
        if not isinstance(item.get(f), str) or not item.get(f):
            errs.append(f"{f} 없음")
    m = item.get("meaning")
    if not isinstance(m, dict) or m.get("verdict") not in MEANING or not str(m.get("reason") or "").strip():
        errs.append("meaning{verdict: 맞음|부분|틀림, reason} 아님")
    for f in ("negation", "omission", "addition"):
        v = item.get(f)
        if not isinstance(v, dict) or v.get("verdict") not in YES_NO or not str(v.get("reason") or "").strip():
            errs.append(f"{f}{{verdict: 있음|없음, where, reason}} 아님")
            continue
        if v["verdict"] == "있음" and not str(v.get("where") or "").strip():
            errs.append(f"{f} 있음인데 where(어느 부분) 없음")
        if "where" not in v:
            errs.append(f"{f}.where 칸 없음(없음이면 null)")
    return errs
