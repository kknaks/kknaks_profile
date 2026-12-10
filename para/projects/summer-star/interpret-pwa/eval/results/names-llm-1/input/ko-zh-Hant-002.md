# 통키 평가 — 시술명 정확도 LLM 채점 (묶음 ko-zh-Hant-002)

당신은 실시간 통역 결과에서 **시술명이 대상 언어(중국어 번체(대만))로 맞게 옮겨졌는지** 채점한다. 판정만 하고 고치지 않는다.
입력: `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/results/names-llm-1/input/ko-zh-Hant-002.json` · 출력(이 경로에 JSON 하나만): `/Users/kknaks/orca/workspaces/kknaks_profile/tongky/para/projects/summer-star/interpret-pwa/eval/results/names-llm-1/output/ko-zh-Hant-002.json`

## 입력
`items[]` = 문장 하나 — `source_text`(말한 원문) · `answer`(확정 정답 번역) · `names[]`(원문에 나온 시술명 · `reference` = 정해 둔 표기 목록, 참고용) · `translations{설정: 번역문}`.
판정 대상 = `targets[]` 의 (sentence_id, setting, name) 전부.

## 판정 — 이름 자리마다 하나
| verdict | 기준 |
|---|---|
| 맞음 | 번역문에 그 시술이 **중국어 번체(대만) 사용자 · 그 나라 피부과 상담에서 같은 시술로 알아보는 이름**으로 들어 있다. `reference` 표기와 글자가 달라도 된다 — 공식 현지명 · 상표 영문 · 통용 음역 · 흔한 다른 표기 모두 맞음. 띄어쓰기 · 대소문자 · 간체/번체 글자 차이(대상 언어 문자 체계 안에서)는 무시 |
| 틀림 | 이름 자리에 무언가 옮겨졌지만 **다른 시술 · 다른 물건 · 뜻 없는 음역 · 일반어로 뭉갬**이라 그 시술로 알아볼 수 없다(예: 울쎄라 → 「超声波」 만, 리쥬란 → 「离婚」, 팔자 → 「八字」 점괘) |
| 빠짐 | 번역문에 그 시술을 가리키는 말이 아예 없다(번역이 비었거나 그 부분을 뺐다) |

- 대상 언어가 아닌 문자로 남겨 둔 경우: 한국어 원문 표기(한글)를 그대로 둔 것은 틀림. 라틴 문자 상표명(예: Ultherapy, Rejuran)은 대상 언어에서 그대로 통용되면 맞음.
- 같은 이름이 문장에 두 번이면 한 자리로 본다(names 목록 그대로).
- `found` 에 번역문 속 그 시술을 가리킨 부분을 짧게 인용(빠짐이면 null). `reason` 한 줄.
- 뜻 · 문장 전체 품질은 보지 않는다 — 시술명만.

## 출력 (JSON 하나, 다른 글 없음)
```json
{"batch": "ko-zh-Hant-002", "items": [
  {"sentence_id": "P-032", "setting": "S1", "name": "울쎄라", "verdict": "맞음", "found": "Ultherapy", "reason": "상표 영문 그대로 — 통용"}
]}
```
- `items` 는 `targets` 와 1:1(빠짐 0 · 남는 것 0 · 중복 0). verdict 는 맞음/틀림/빠짐 전체 글자.
