# 발주서 — 2차 튜닝: 1차에서 못 잡은 것 조사 · 언어쌍별 단어집 후보 · 최적해 찾는 방법 (read-only 분석)

## 사용자 방향 (정해짐)
1. **1차 측정에서 엔진이 잘 못 잡은 것부터 잡는다.** 단어집에 넣는 순서는 1차에서 틀리거나 빠진 말이 먼저다.
2. **측정하면서 최적해를 찾는다.** 한 번 넣고 끝이 아니라, 넣고 → 재고 → 고치고를 반복한다.
3. **언어를 다 넘기지 않는다.** 언어쌍마다 그 쌍의 언어(ko + 상대 언어 하나) 표기만 골라 넣는다.
- 대상 엔진: Soniox · DeepL (GPT 제외). 2차 조건 = Soniox ③(프롬프트+단어집) · DeepL ②(Voice+단어집) · DeepL ③(받아쓰기 → 텍스트 번역, 프롬프트+단어집). 아티팩트 5장 참고.

## 읽을 것
- 단어집 원천: `para/projects/summer-star/interpret-pwa/eval/tuning/lexicon.json` (631줄 · type 시술명/부위/고민 · level · proper · from · 7개 언어 names)
- 프롬프트: `eval/tuning/prompt.json`
- 1차 결과: `eval/results/full-1/` — `sheet/*.jsonl`(번역문) · `scores.json`(행 = pair × sentence × engine · names.items[] 의 result 맞음/틀림/빠짐 · numbers · meaning/negation/omission/addition 의 verdict · reason · where)
- 채점 기준표: `eval/check/names-by-lang.json`
- 정답 · 원문: `eval/data/*`
- 엔진 한도: `eval/engine/soniox-tuning.md`(context 문서 한도 8,000 토큰 ≈ 1만 자 · 운영 실측 2.2~2.5만 자 통과) · `eval/engine/deepl-tuning.md`(spoken terms 언어 목록 하나 300자 · glossary 쌍별 · th/yue 불가)

## 조사할 것
### A. 1차에서 못 잡은 것 — 엔진 × 언어쌍(12) 별
- 시술명: `names.items` 에서 틀림 · 빠짐 → lexicon 줄(id)로 연결. 쌍마다 「못 잡은 낱말 · 횟수 · 엔진」 표.
- 시술명 말고도: LLM 판정 부분/틀림 사유(`meaning.reason` · `omission.where` · `addition.where` 등)에 나온 말 중 lexicon 의 부위 · 고민 줄과 맞는 것. 맞는 줄이 없는 말은 「lexicon 에 없는 말」 목록으로 따로(나중에 lexicon 보강 후보).
- 원인 갈래도 가능한 만큼: 인식에서 틀렸나(원문 전사가 있으면 — sheet 의 원문 인식 칸 확인) / 번역에서 틀렸나. 인식 틀림 → 인식 단어집(terms · spoken_terms), 번역 틀림 → 번역 단어집(translation_terms · glossary) 으로 갈 말을 가른다.
- 수치(numbers) 틀림이 몰린 쌍도 표로(단어집이 아니라 프롬프트로 다룰 후보).

### B. 언어쌍별 단어집 후보 목록
- 쌍마다(12) · 엔진마다(Soniox · DeepL) **그 쌍의 언어만** 뽑은 목록. 순서 = ① A 의 못 잡은 말(횟수 많은 순) ② 운영 고유명사(proper) ③ 나머지 시술명 ④ 부위 ⑤ 고민 대·중 ⑥ 고민 소.
- 방향에 맞게: ko→X 는 인식 = ko 표기, 번역 = ko → X 대표. X→ko 는 인식 = X 표기(+aliases), 번역 = X 표기 → ko.
- 엔진 형식 크기를 줄마다 누적해서: Soniox(context JSON 글자 수, 프롬프트 포함) 1만 자 · 2.5만 자 지점이 몇 번째 줄인지 / DeepL spoken terms 300자 지점 · glossary(th · yue 는 불가 표시).
- 결과 파일: `eval/tuning/candidates/<engine>-<pair>.json` (줄 = lexicon id · 순위 · 까닭(1차 못 잡음 n회 / proper / type) · 넣는 칸(인식/번역) · 누적 크기).

### C. 최적해 찾는 방법 — 설계안 (실행하지 않음)
- 「넣고 → 재고 → 고치고」 반복 절차를 제안한다: 한 바퀴에 무엇을 바꾸나(단어집 길이 · 칸) · 어떤 문장으로 재나 · 언제 멈추나.
- **과적합 막기**: 같은 174문장으로 고르고 재면 점수가 부풀려진다. 문장을 「고르는 쪽 / 확인하는 쪽」으로 나누는 방법(예: 반반 · 시술명이 양쪽에 고르게)과 그 나눔 결과를 제안한다. 최종 점수는 확인하는 쪽으로.
- 한 바퀴 비용 · 시간 근사(문장 수 × 실시간 길이 · 동시 10 연결 기준).
- Soniox context 한도는 실물로 재야 한다 — 쌍마다 B 의 누적 크기 몇 지점(1만 · 1.5만 · 2만 · 2.5만 · 3만 자)으로 연결만 해 보는 확인 절차를 적는다(실행하지 않음).

## 결과물
- `para/projects/summer-star/interpret-pwa/eval/tuning/survey-1.md` — A 표(엔진 × 쌍) · B 요약(쌍별 후보 수 · 한도 지점) · C 설계안 · 「lexicon 에 없는 말」 목록 · 사용자가 정할 것.
- `eval/tuning/candidates/*.json` (B).
- (선택) 재현 스크립트는 `eval/tuning/scripts/` 에.

## 하지 말 것
- API 호출 · 실행기 수정 · lexicon.json 수정 금지(보강 후보는 목록으로만). 커밋 · 푸시 금지. `.env` 열지 않기.
- 공개 레포 — 키 · 개인 정보 금지.
- 한국어로 쓴다.

## 끝나면
`orchestration/work/tongky/tuning-survey-report.md` 에 5~10줄(만든 파일 · 쌍별 못 잡은 낱말 수 상위 · 한도 지점 요약 · C 핵심 · 정할 것) 후 worker_done.
