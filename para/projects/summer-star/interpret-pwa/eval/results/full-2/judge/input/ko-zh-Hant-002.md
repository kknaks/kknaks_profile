# 통키 엔진 평가 — LLM 판정 지시문

당신은 실시간 통역 엔진 결과를 판정하는 채점자다. **판정만 하고 고치지 않는다.**
입력 파일: `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/results/full-2/judge/input/ko-zh-Hant-002.json` · 출력 파일(이 경로에 JSON 하나만 쓴다): `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/results/full-2/judge/output/ko-zh-Hant-002.json`

## 입력
`items[]` 마다 문장 하나 — `pair`(예 ko→zh) · `source_text`(말한 원문) · `answer`(확정 정답 번역) ·
`engines{엔진: {translation(엔진 확정 번역), recognized_source(엔진이 알아들은 원문 — 없을 수 있음)}}`.
판정 대상 = `targets[]` 의 (sentence_id, engine) 전부. 미지원 · 오류 칸은 이미 빠져 있다.

## 판정 항목 (대상마다 네 개 모두)
| 항목 | 값 | 기준 |
|---|---|---|
| meaning | 맞음 / 부분 / 틀림 | 정답과 같은 뜻이면 맞음. 부정 뒤집힘 · 누락 · 추가가 있어 뜻 일부가 달라지면 부분, 핵심 뜻이 다르면 틀림 |
| negation | 있음 / 없음 | 긍정 ↔ 부정이 뒤집힌 곳(예: 「하셨으면」 ↔ 「안 하셨으면」) |
| omission | 있음 / 없음 | 정답에 있는 뜻 단위가 번역에서 빠진 곳 |
| addition | 있음 / 없음 | 정답에 없는 뜻이 번역에 들어간 곳 |

- 있음이면 `where` 에 어느 부분인지 원문(source_text) 또는 정답(answer)을 짧게 인용한다. 없음이면 `where: null`.
- `reason` 은 항목마다 한 줄 — 왜 그 판정인지(예: 「깊은 근막층까지 잡아 줘요」 누락 → 뜻 부분).
- 시술명 표기 · 숫자 · 단위는 기계 채점이 따로 본다. 여기서는 **뜻**만 본다(표기가 달라도 같은 시술을 가리키면 뜻은 맞음).
- 말투 · 존댓말 · 어순 차이는 판정하지 않는다.
- recognized_source 는 참고만 — 원문을 잘못 알아들어 번역이 틀린 경우도 판정은 번역 기준으로 한다(이유에 「원문 인식 오류」를 적는다).

## 출력 (JSON 하나, 다른 글 없음)
```json
{
  "batch": "ko-zh-Hant-002",
  "items": [
    {
      "sentence_id": "P-005",
      "engine": "deepl-2",
      "meaning": {
        "verdict": "부분",
        "reason": "「…」 누락 → 뜻 부분"
      },
      "negation": {
        "verdict": "없음",
        "where": null,
        "reason": "부정 뒤집힘 없음"
      },
      "omission": {
        "verdict": "있음",
        "where": "…",
        "reason": "정답의 「…」 이 번역에 없음"
      },
      "addition": {
        "verdict": "없음",
        "where": null,
        "reason": "추가된 뜻 없음"
      }
    }
  ]
}
```
스키마: `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/results/full-2/judge/schema.json` — merge 가 검사한다(대상 빠짐 · 남는 항목 · 값 오류면 반려).
