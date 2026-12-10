# 발주서 — 2차 튜닝 실행기 (eval-tuning) · full-2 직전 실물 시범까지

## 목표
1차 실행기에 **튜닝 조건을 옵션으로** 붙여, 같은 실행기로 1차(끔)와 2차(튜닝) 를 돌릴 수 있게 한다. 2차 조건 3개(Soniox ③ · DeepL ② · DeepL ③)를 구현하고, 단어집 · 프롬프트 준비물을 확정하고, **실물 시범(작은 규모)** 까지 통과시킨다. full-2 본 실행은 코디가 한다.

## 작업 위치
`para/projects/summer-star/interpret-pwa/eval/` (아래 `eval/`). 코디 워크트리 · 다른 편집 워커 없음.

## 먼저 읽을 것
1. 설계: 아티팩트 5장과 같은 내용 — 아래 「정해진 것」이 정본. 3장(평가 방법)은 `orchestration/work/tongky/eval-plan.html` `<section id="p3">`.
2. 조사: `eval/tuning/survey-1.md`(후보 · 압축 규칙 · 나눔 · C 설계) · `eval/engine/soniox-tuning.md` · `eval/engine/deepl-tuning.md` · `eval/engine/deepl.md` · `soniox.md`.
3. 준비물: `eval/tuning/prompt.json` · `lexicon.json` · `candidates/*.json` · `split-1.json` · `scripts/survey.py`(`--rank-from select`).
4. 1차 실행기: `eval/scripts/README.md` · `run/` · `score/` · `judge/` · `report/` · `tests/` · `config.json` · 1차 보고 `orchestration/work/tongky/eval-runner-report.md` · `eval-fix-report.md`.
5. 문서 MCP: `deepl-docs` · `soniox-docs` (세션 도구 없으면 curl JSON-RPC — survey/research 보고 참고). 프로토콜은 문서로 확인, 추측 금지.

## 정해진 것 (사용자 결정 · 바꾸지 않는다)
- 조건 3개를 **같은 문장에 동시에**(1차와 같은 방식 · 12쌍 × 174문장 · 0.1초 조각 · 끝 무음 2초 · 문장마다 새 연결). 기록지 번역문1·2·3 = `soniox-3` · `deepl-2` · `deepl-3`.
- GPT 는 2차에서 뺀다.
- 언어쌍마다 **그 쌍의 언어만**(ko + 상대 언어) 단어집을 뽑는다. context 는 최대한 압축(survey-1 B-0′ 규칙 (1)~(5), (3) 은 「① 줄만 자기 매핑 남김」 절충, (4) 는 번역 칸에 aliases 안 넣음).
- **한 번에 돌린다**(바퀴 반복 안 함). 넣는 값:

| 조건 | 프롬프트 | 인식 단어집 | 번역 단어집 |
|---|---|---|---|
| `soniox-3` | `context.general` = 운영 3쌍 · `context.text` = 운영 4문장 + 숫자 지시 1줄 | `context.terms` = 원문 언어 표기(ko→X 는 ko 이름 · X→ko 는 현지 표기 + aliases) · 후보 전부 | `context.translation_terms` = 그 방향만 · 후보 전부 |
| `deepl-2` | (Voice 에 칸 없음) | `spoken_terms` = 원문 언어 표기 · 300자까지 · 후보 순서대로 | `glossary` = 그 쌍 후보 전부 (th · yue 불가 → 없이) |
| `deepl-3` | `/v2/translate` 에 `custom_instructions` = 운영 text 4문장 + 숫자 지시(한 개 300자 이하로 나눔) · `context` = 운영 general 3쌍 | Voice 받아쓰기에 `spoken_terms`(deepl-2 와 같음) | `glossary`(deepl-2 와 같음) · `model_type: quality_optimized` |

- 후보 순서: ① 1차 못 잡은 말(**고르는 쪽 87문장 기준 — `survey.py --rank-from select` 로 다시 생성**) ② 운영 고유명사(proper) ③ 나머지 시술명. 1차에서 안 틀린 부위 · 고민은 넣지 않는다.
- **숫자 지시**: `prompt.json` 의 운영 원문 칸(general · text)은 그대로 두고, `tuning_additions` 칸을 새로 만들어 한 줄 추가 — 영어 한 문장, 뜻: 「숫자 · 단위 · 횟수 · 기간은 바꾸거나 빼지 말고 그대로 옮긴다」. 운영 text 와 같은 문체.
- **lexicon-2**: survey-1 A-4 「lexicon 에 없는 말」 중 **고르는 쪽 87문장에서 나온 말만** 추가(7개 언어 표기 · `made: worker` · `from: ["survey-1-select"]`). version `lexicon-2`. lexicon-1 줄은 바꾸지 않는다. 추가 후 후보 다시 생성.
- 문장 나눔 `split-1.json`(select 87 / verify 87) 을 기록지 · scores 에 `split` 칸으로 싣는다.

## 만들 것
1. **조건 옵션**: `--condition <이름>`(여러 개 쉼표 · 기본 없음 = 1차와 똑같이 끔 — 1차 재현 · 기존 시험 53개 통과 유지). 조건 정의는 설정 한 곳(`config.json` 의 `conditions` 또는 `eval/tuning/conditions.json`). 실행기가 실행 때 공통 `prompt.json` + 쌍별 후보에서 엔진 형식으로 뽑는다(엔진별 사전 파일을 손으로 두지 않는다).
2. **Soniox**: `config_message` 에 context 네 칸. 크기(글자 수)를 run.json 에 기록. `invalid_request`(한도 초과) 면 실패로 기록하고 멈춤(조용히 줄이지 않는다 — 보고).
3. **DeepL ②**: spoken terms 모음 · glossary(v3 다국어)를 API 로 만들고(같은 내용이면 다시 만들지 않게 해시로 재사용) 세션 요청에 id 를 넣는다. 만든 id · 해시는 `eval/tuning/deepl-resources.json`(키 없음). zh-Hant 원문 spoken terms 는 번체 그대로, glossary 언어 코드는 문서 · 실물로 확인.
4. **DeepL ③** 새 엔진 모듈: Voice 세션(받아쓰기 — 대상 언어 없이 가능한지 확인, 안 되면 대상 하나 받고 무시)으로 원문 확정 → 확정 조각마다(또는 문장 끝에) `/v2/translate` 호출. 번역 결과를 번역문으로. 시각: 받아쓰기 확정 시각 · 번역 응답 시각을 따로 기록(**단계별 지연**). 첫 반응 · 완료 지연 정의는 1차와 같게(완료 = 말 끝 → 마지막 번역 응답).
5. **회당 실제 비용**: Soniox 는 usage logs 를 요청 단위로(`client_reference_id` 로 문장 · 조건 연결 — 오디오 · context 입력 토큰 · 출력 토큰 · cost_usd). DeepL 은 조건 · 쌍 전후 사용량(받아쓰기 분 · 번역 글자) — 분당 단가가 없으면 「단가 미정」 그대로. `usage.json` · scores 의 cost 칸에 실제값.
6. **채점 · 판정 · 집계**: 엔진 이름 대신 조건 이름(`soniox-3` 등)으로 돌아가게. 시술명 항목마다 「단어집에 들어 있었나」(`in_lexicon`) 칸 추가. judge split/merge · report 가 full-2 로 돌게.
7. **시험**: fake 로 조건 3개 끝까지(기록지 · run.json 조건 값 · split 칸), 단어집 뽑기 단위 시험(쌍 언어만 · 방향 · 압축 규칙 · 300자 자르기 · th/yue glossary 없음), 기존 53개 통과.
8. **실물 시범**: `--condition soniox-3,deepl-2,deepl-3 --sentences 2 --parallel 3` 로 12쌍(DeepL 은 yue 미지원 칸 그대로 · deepl-3 의 ko-yue 는 문서상 가능하면 시도) 실행 → score 까지. 확인할 것: context 가 받아들여짐(한도 · 첫 반응 지연) · spoken terms / glossary 가 적용됨(가능하면 적용 흔적) · deepl-3 단계별 시각 · 회당 실제 비용이 문장 단위로 잡힘. 시범 실행ID `pilot-2`.

## 금지
- full-2 본 실행 금지(시범까지만). 시범 외 유료 호출 금지. GPT · ElevenLabs 호출 금지.
- 키 출력 · 복사 · 로그 금지(.env 는 키 이름만).
- `eval/data/` · `eval/audio/` · `eval/check/` · `eval/engine/` · `eval/results/full-1/` 수정 금지. lexicon-1 줄 수정 금지.
- interpret-pwa 레포 수정 금지. commit · push 금지. 공개 레포 — 개인 정보 금지.

## 보고
`orchestration/work/tongky/eval-tuning-report.md`: 바꾼 · 만든 파일 · 시험 결과 · 시범 결과(쌍별 context 글자 수 · 받아들여짐 · 첫 반응/완료 지연 · deepl-3 단계별 지연 · 회당 실제 비용) · 「문서에 없음/가정」 · 코디가 돌릴 full-2 명령(`run` → `score` → `judge split` → `merge` → `report`). 한국어. 끝나면 worker_done.
