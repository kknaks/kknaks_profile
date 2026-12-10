# 발주서 — 통키 엔진 평가 스크립트 4개 구현 (eval-runner)

## 목표
Soniox · GPT · DeepL 실시간 통역 비교 평가용 스크립트 4개를 만든다. **유료 API 실물 호출은 하지 않는다**(키가 아직 없다 — 실물 1회 시험은 코디가 키를 받은 뒤 한다). 가짜 엔진으로 끝까지 도는 것까지가 완료 조건이다.

## 작업 위치 (이 워크트리 = 코디 워크트리 · 다른 편집 워커 없음)
`para/projects/summer-star/interpret-pwa/eval/` (아래 `eval/`)

## 반드시 먼저 읽을 것 (전부)
1. 설계 정본 — 아티팩트 3탭 내용과 같은 HTML: `orchestration/work/tongky/eval-plan.html` 의 `<section id="p3">` (평가 기준 · 평가 방법 · 기록지 · 4 실측→측정 플로우 · 5 실행기 구조). **이 설계와 다르게 만들지 않는다.** 설계에 없는 선택은 ask 로 묻는다.
2. 엔진 조사: `eval/engine/soniox.md` · `openai.md` · `deepl.md` · `README.md` (연결 · 언어 지정 · 오디오 형식 · 끝 신호 · 이벤트 이름 · 출처 URL). 프로토콜 세부는 그 출처 URL 의 공식 문서로 확인한다. 추측 금지 — 문서에 없으면 코드 주석 + 보고서에 「문서에 없음」.
3. `eval/scripts/README.md` (디렉토리 · 모듈 · 쓰는 파일)
4. 입력(읽기 전용): `eval/data/ko-sentences.json` · `ko-translations.json` · `ko-directions.json` · `eval/audio/manifest.json` · `eval/check/decisions.json`(시술명 고정 표기 · 허용 현지명) · `eval/raw/ko-sentences.json` 의 `names`(이름표 240)
5. Soniox 운영 설정 참고(읽기 전용): `/Users/kknaks/git/toy_pr2/interpret-pwa` 의 `origin/main` — `git show origin/main:back/app/service/interpret/soniox.py` 등. 운영과 같은 모델 · 끝점 설정을 쓰되 **1차는 사전(context) 끔**. 그 레포는 fetch/show 만, 체크아웃 · 수정 금지.

## 만들 것

### 1. `eval/scripts/run/` — 실행기
- 모듈: `jobs` · `audio` · `stream` · `engines/{base,soniox,gpt,deepl,fake}` · `record` · `usage` + 진입점(CLI)
- 엔진 모듈은 같은 인터페이스(연결 · 원문/대상 언어 지정 · 오디오 조각 송신 · 끝 신호 · 이벤트 수신 · 닫기). `fake` 엔진은 시험용(지연 · 부분/확정 결과 · 오류를 흉내).
- 실행 단위: 묶음 = 엔진 × 방향·언어 쌍(174회). 돌리는 순서 = 쌍 하나를 고르고 **같은 문장을 선택된 엔진들에 동시에**(각각 새 웹소켓) 넣는다. 12쌍: ko→{zh,zh-Hant,yue,ja,en,th}, {zh,zh-Hant,yue,ja,en,th}→ko.
- 입력: 실제 말 속도로 0.1초 조각 · 끝 무음 2초 · 엔진별 끝 신호 · 남은 결과 다 받고 닫기. 문장마다 새 연결.
- 언어 지정: 원문 · 대상 모두(엔진 조사 표대로). GPT 는 원문 지정 칸 없음 → 기록에 표시. DeepL 은 yue 미지원 → 그 칸 「미지원」 기록, 호출 안 함. zh-Hant 원문 → 엔진 문서대로(Soniox · DeepL 은 zh).
- 오디오: Soniox · DeepL 은 mp3 그대로(엔진 문서가 허용하는 형식), GPT 는 24 kHz PCM16 mono 로 변환(변환 결과는 git 제외 캐시).
- 시각: 연결 연 때 · 첫 조각 보낸 때 · 마지막 조각 보낸 때 · 첫 결과 받은 때 · 마지막 확정 번역 받은 때 (단조 시계 ms).
- 기록(설계 「어디에 무엇을」 그대로): `eval/results/<실행ID>/sheet/<쌍>.jsonl`(기록지 — 1문장 1줄: 쌍 · 문장 ID · 원문 · 정답 · 엔진별 {확정 번역, 알아들은 원문, 시각, 보낸 오디오 길이, 예상 비용, 오류/미지원}) · `raw/<쌍>/<엔진>.jsonl`(이벤트 원본) · `usage.json` · `run.json`(모델 · 설정 · 언어 지정 값 · manifest 해시 · 시각).
- 예상 비용 = 보낸 오디오 길이 × 단가(단가는 설정 파일 한 곳, 엔진 조사 값).
- usage: 쌍마다 실행 전후 계정 사용량을 찍는 자리. 엔진별 사용량 조회 API 가 문서에 있으면 구현, 없으면 「수동 입력」 칸으로 남기고 보고서에 적는다.
- 이어 돌리기: 같은 실행ID 로 다시 돌리면 끝난 줄은 건너뛰고 오류 난 (문장, 엔진)만 다시.
- 동시성: 엔진별 한도 설정값(Soniox 10 기준) · 429 면 기다렸다 재시도.
- 옵션: `--engines` · `--pairs` · `--sentences`(시범 3문장 등) · `--run-id` · `--dry-run`(fake).

### 2. `eval/scripts/score/` — 기계 채점
- 기록지 → 엔진별 평가 행: 시술명(원문 names 마다 결과에 고정 표기 또는 허용 현지명이 있나 — 맞음/틀림/빠짐 · 개수 · 틀린 이름) · 수치(숫자 · 단위 · 기간 · 횟수 정규화 후 대조 — 맞음/틀림/빠짐/해당 없음) · 첫 반응 지연 · 완료 지연 · 예상 비용.
- 항목마다 사유 문자열([기계]). 결과 `scores.json`.
- 간체/번체 · 전각/반각 · 숫자 표기(한자 숫자 · 단위 표기) 정규화 규칙은 한 파일에 모으고 단위 시험을 둔다.

### 3. `eval/scripts/judge/` — LLM 채점 도우미 (판정은 하지 않는다)
- `split`: 기록지를 쌍별(또는 N줄) 묶음으로 나눠 Claude Code 워커 입력 파일 + 판정 지시문(뜻 맞음/부분/틀림 · 부정 · 누락 · 추가 있음/없음 + 어느 부분 · 항목별 사유 · 출력 JSON 스키마)을 만든다.
- `merge`: 워커 출력 JSON 을 스키마 검사(문장 ID · 엔진 · 항목 빠짐 없음)한 뒤 `scores.json` 에 [LLM] 사유와 함께 합친다. 사람 확인 행(항목 · 원래 판정 · 바꾼 판정 · 사유) 칸도 둔다.

### 4. `eval/scripts/report/` — 집계
- `scores.json` + `usage.json` → `summary.json`: 엔진 × 방향 × 언어 칸마다 시술명 · 수치 · 뜻 정확도, 부정/누락/추가 건수, 첫 반응 · 완료 지연 중앙값/p90, 예상 회당 비용 · 실제 회당 비용(있으면), 미지원/오류 수.

### 5. `eval/audio/generate.py` 키 검사 고치기
- 지금은 `eval/.env` 에 `ELEVENLABS_API_KEY` 말고 다른 키가 있으면 오류. → **필요한 키만 읽고 다른 키는 무시**하도록 그 검사만 바꾼다. 생성 로직 · 설정 · 다른 동작은 건드리지 않는다. 기존 시험이 있으면 통과 유지.

### 공통
- 키는 `eval/.env` 의 `SONIOX_API_KEY` · `OPENAI_API_KEY` · `DEEPL_API_KEY` 에서만 읽는다(다른 키 무시). 키 값 출력 · 로그 · 파일 기록 금지.
- `eval/results/**/raw/` · 오디오 변환 캐시 · `.env` 는 git 제외(.gitignore). 기록지 · scores · summary · usage · run.json 은 추적.
- Python 표준 + 필요한 최소 의존성. 의존성 · 실행법은 `eval/scripts/README.md` 에 추가(기존 표는 유지하고 실행법 절만 추가).
- 모든 스크립트 `--help`.

## 완료 조건 (전부)
1. fake 엔진으로 `run` 이 12쌍 중 2쌍 × 3문장 × 엔진 3개(fake 를 세 이름으로)를 끝까지 돌려 기록지 · raw · run.json · usage.json 을 만든다. 같은 run-id 재실행 시 건너뛰기 동작.
2. `score` → `judge split` → (가짜 워커 출력 파일로) `judge merge` → `report` 가 이어서 돌고 `summary.json` 이 나온다.
3. 정규화 · 시술명 판정 단위 시험 통과(예: 「Ultherapy PRIME」 있음/없음, 「50 units = 50유닛 = 五十单位」, 번체/간체).
4. 실제 엔진 모듈 3개는 공식 문서 기준으로 구현하되 **실물 호출하지 않음** — 각 모듈 상단에 근거 문서 URL, 문서에 없어 가정한 곳은 「가정」 표시.
5. `audio/generate.py` 키 검사 변경 + `ELEVENLABS_API_KEY` 와 다른 키가 같이 있는 임시 env 로 검사 통과 확인(유료 호출 없이 — 검사 함수만).
6. 입력 파일 해시 불변: `eval/data/*` · `eval/audio/manifest.json` · `eval/audio/**/*.mp3`(목록 · 크기 동일).

## 금지
- 유료 API 호출(Soniox · OpenAI · DeepL · ElevenLabs) — 0회.
- 키 출력 · 복사. `eval/.env` 내용 읽어서 출력 금지(키 이름 존재 확인만).
- `eval/data/` · `eval/audio/*.mp3` · `manifest.json` · `voice-config.json` · `validation.json` · `eval/raw/` · `eval/review/` · `eval/check/` · `eval/engine/` 수정 금지.
- 코드 레포(`/Users/kknaks/git/toy_pr2/interpret-pwa`) 수정 · 체크아웃 금지.
- commit · push 금지. 사용자 포트 · 프로세스 건드리지 않기.

## 보고
`orchestration/work/tongky/eval-runner-report.md` 1개: 만든 파일 목록 · 완료 조건 1~6 결과(명령과 출력 요약) · 엔진 모듈별 「문서에 없음/가정」 목록 · usage 조회 가능 여부 · 키 받은 뒤 코디가 할 실물 1회 시험 명령.
