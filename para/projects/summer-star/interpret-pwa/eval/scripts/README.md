# 평가 스크립트

설계는 아티팩트 3탭(평가 계획) 4번 · 5번. 키는 `eval/.env` 에서만 읽고 출력하지 않는다.

| # | 디렉토리 | 스크립트 | 하는 일 | 쓰는 파일 |
|---|---|---|---|---|
| 1 | run/ | 실행기 | 쌍마다 같은 음성을 세 엔진에 실시간 속도로 동시에 흘려 넣고 기록 | results/<실행ID>/sheet/<쌍>.jsonl · raw/ · usage.json · run.json |
| 2 | score/ | 기계 채점 | 시술명 · 수치 · 지연 · 비용 평가 행 + 사유 | results/<실행ID>/scores.json |
| 3 | judge/ | LLM 채점 도우미 | 기록지를 워커 입력으로 나누고, Claude Code 워커 판정(뜻 · 부정 · 누락 · 추가)을 검사해 합침 | results/<실행ID>/judge/ · scores.json |
| 4 | report/ | 집계 | 엔진 × 방향 × 언어 표 | results/<실행ID>/summary.json → 4탭 |

## run/ 모듈

| 모듈 | 하는 일 |
|---|---|
| jobs | 12쌍 × 174문장 작업 목록 · 음성 · 정답 연결 |
| audio | mp3 → 엔진 형식 (GPT 만 24 kHz PCM16) |
| stream | 같은 음성을 여러 엔진에 말 속도로 동시에 · 끝 무음 2초 · 끝 신호 |
| engines/soniox · gpt · deepl | 같은 모양의 엔진 모듈 — 웹소켓 · 원문/대상 언어 지정 · 결과 받기 |
| engines/deepl3 | (2차) DeepL ③ 두 단계 — Voice 받아쓰기 → 문장마다 `/v2/translate` · 단계별 시각(stages) |
| conditions | (2차) `eval/tuning/conditions.json` 조건을 쌍마다 엔진 형식 값으로 뽑음(Soniox context · spoken terms 300자 · glossary · translate 값) |
| deepl_resources | (2차) DeepL spoken terms 모음 · glossary(v3)를 API 로 만들고 내용 해시로 재사용 → `eval/tuning/deepl-resources.json` |
| record | 기록지 한 줄 + raw 이벤트 |
| usage | 쌍마다 실행 전후 계정 사용량 |

## 키 (eval/.env)

```
SONIOX_API_KEY=
OPENAI_API_KEY=
DEEPL_API_KEY=
```

## 실행법

### 의존성 · 설치 (한 번)

Python 3.12+ · `ffmpeg`(GPT 용 24 kHz PCM16 변환 · mp3 끝 무음 만들기). 파이썬 의존성은 [requirements.txt](requirements.txt) 셋뿐 —
`websockets`(엔진 웹소켓) · `opencc-python-reimplemented`(간체↔번체) · `pytest`(시험).

```sh
cd eval/scripts
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -m pytest -q tests        # 정규화 · 시술명 · 수치 · 키 검사 · 판정 스키마 · 엔진 3개(로컬 가짜 서버) · 2차 조건(test_tuning)
```

모든 명령은 `eval/scripts` 에서 `.venv/bin/python -m <디렉토리>` 로 돈다. 다 `--help` 가 있다.
설정(단가 · 동시 한도 · 모델 · 언어 지정 값 · 시술명 표 경로)은 [config.json](config.json) 한 곳. `assumption: true` 는 문서에 없어 가정한 값.

### 1. 실행 (run)

```sh
# 시험 — 가짜 엔진(네트워크 · 키 없음), 결과는 results/dry-<실행ID>/ (git 제외)
.venv/bin/python -m run --dry-run --run-id check --pairs ko-zh,zh-Hant-ko --sentences 3
# 실물 — 시범 3문장 · 쌍 하나
.venv/bin/python -m run --run-id pilot-1 --pairs ko-zh --sentences F-012,P-032,F-014
# 실물 — 전체(12쌍 × 174문장 × 3엔진)
.venv/bin/python -m run --run-id full-1
```

- `--engines soniox,gpt,deepl` · `--pairs <쌍,…>`(ko-zh · ko-zh-Hant · ko-yue · ko-ja · ko-en · ko-th · zh-ko · zh-Hant-ko · yue-ko · ja-ko · en-ko · th-ko) ·
  `--sentences <ID,…>` 또는 숫자 N(앞 N문장) · `--parallel N`(쌍 안 동시 문장 수, 기본 1).
- **이어 돌리기**: 같은 `--run-id` 로 다시 돌리면 끝난 칸(ok · 미지원)은 건너뛰고 오류 칸 (문장, 엔진)만 다시 돈다.
- 429 는 `config.json retry` 대로 기다렸다 다시. DeepL 광둥어(yue) 두 방향은 호출 없이 「미지원」.
- 키는 `eval/.env` 의 `SONIOX_API_KEY` · `OPENAI_API_KEY` · `DEEPL_API_KEY` 만 읽는다(다른 키 무시 · 값 출력 안 함).
- 사용량: `usage.json` — Soniox 는 usage-logs API 로 자동(요청마다 `client_reference_id = <실행ID>:<쌍>:<문장>`), DeepL 은 `/v2/usage`
  speechToText 분 차이 자동(금액은 단가 문서에 없어 수동), GPT 는 조회 API 가 admin 키를 요구해 수동.
  수동 칸 = `pairs.<쌍>.<엔진>.manual_actual_cost_usd` (채운 뒤 `report` 를 다시 돌리면 실제 회당 비용이 나온다).

### 1′. 2차 튜닝 조건 (`--condition`)

```sh
# 시험(fake)
.venv/bin/python -m run --dry-run --run-id t --condition soniox-3,deepl-2,deepl-3 --sentences 2 --time-scale 0.05
# 실물 시범(12쌍 × 2문장)
.venv/bin/python -m run --run-id pilot-2 --condition soniox-3,deepl-2,deepl-3 --sentences 2 --parallel 3
```

- 조건 정의 = `eval/tuning/conditions.json` 한 곳. 칸 이름 = 조건 이름(기록지 · scores · judge · report 모두). `--engines` 와 같이 못 씀.
  **`--condition` 을 안 주면 1차와 똑같다**(context · 단어집 없음 · split 칸 없음).
- 값 = `tuning/prompt.json`(운영 원문 + `tuning_additions` 숫자 지시 1줄) + `tuning/candidates/<soniox|deepl>-<쌍>.json`
  (lexicon-2 · `survey.py --rank-from select`). 쌍마다 실제로 넣은 값 전부 = `results/<실행ID>/conditions/<조건>/<쌍>.json`,
  요약(글자 수 · 개수 · 자원 id · 해시) = `run.json conditions.<쌍>.<조건>` · 기록지 칸 `tuning`.
- soniox-3: `config_message.context` 네 칸. Soniox 가 400/`invalid_request` 로 거절하면 **그 칸을 오류로 적고 실행을 멈춘다**(exit 2 · 줄이지 않음).
- deepl-2: Voice 세션에 `spoken_terms_id` · `glossary_ids`. deepl-3: Voice(대상 없이 받아쓰기 · spoken terms) → 원문 확정 조각을 문장부호까지
  모아 `/v2/translate`(glossary_id · custom_instructions · context · `quality_optimized`). ko-yue 는 deepl-3 만(텍스트 YUE · 지시 · glossary 없이).
- 기록지 줄에 `split`(split-1 select | check). DeepL ③ 칸에 `stages[]`(조각마다 원문 확정 · 번역 요청 · 응답 ms) · `translate_billed_characters`.
- 실제 비용: Soniox = usage logs 요청 단위(`client_reference_id = <실행ID>:<쌍>:<문장>:<조건>`) → `usage.json pairs.<쌍>.<조건>.requests.<문장>`
  (context 입력 · 오디오 · 출력 토큰 · cost_usd). 로그가 늦으면 `--run-id <ID> --refresh-usage`. DeepL = 쌍마다 계정 분 · 번역 글자 차이
  `pairs.<쌍>.deepl`(deepl-2 · 3 합 — 같은 키 동시라 못 나눔) · 단가 미정. 보고 태그 `X-DeepL-Reporting-Tag` 도 같은 꼴.

### 2. 기계 채점 (score)

```sh
.venv/bin/python -m score --run-id pilot-1     # → results/pilot-1/scores.json
```

다시 돌려도 LLM · 사람 판정은 남는다(번역이 바뀐 행만 LLM 판정을 비운다).
행마다 `split`. 2차 조건 칸은 `condition` · `names.items[].in_lexicon`(+ `in_lexicon_fields` 인식/번역 · `lexicon_id`) ·
`cost.actual_usd`(Soniox) · `latency.stages`(DeepL ③ 받아쓰기 확정 = 마지막 원문 확정 − 말 끝 · 번역 = 마지막 번역 응답 − 마지막 원문 확정).

### 3. LLM 채점 도우미 (judge)

```sh
.venv/bin/python -m judge split --run-id pilot-1 [--lines 30] [--only-missing]
#   → results/pilot-1/judge/input/<묶음>.json + <묶음>.md(판정 지시문) + judge/schema.json
#   Claude Code(터미널에서 직접 또는 워커 발주)가 <묶음>.md 를 읽고 judge/output/<묶음>.json 을 쓴다
.venv/bin/python -m judge merge --run-id pilot-1 [--partial]
#   스키마 검사(대상 빠짐 · 남는 항목 · 값) 통과분만 scores.json 에 [LLM] 사유와 합친다
```

사람 확인: 판정을 바꿀 때만 `scores.json` 의 그 행 `human` 배열에
`{"item": "meaning", "original": "부분", "changed": "맞음", "reason": "…", "at": "…"}` 를 넣는다. 집계는 이 값을 쓴다.

### 4. 집계 (report)

```sh
.venv/bin/python -m report --run-id pilot-1    # scores.json + usage.json → results/pilot-1/summary.json
.venv/bin/python -m report --run-id full-2 --split check   # 2차 최종 점수 = 확인하는 쪽만 → summary-check.json
```

2차 칸에는 `names_in_lexicon`(단어집에 든 이름 / 안 든 이름 맞음률) · `latency_stages`(DeepL ③) · `cost.actual_rows`(행 단위 실제값)가 더 붙는다.

### 결과 파일과 git

| 파일 | git |
|---|---|
| `results/<실행ID>/sheet/*.jsonl` · `scores.json` · `summary.json` · `usage.json` · `run.json` · `judge/` | 추적 |
| `results/<실행ID>/raw/` · `eval/.cache/`(GPT 변환 음성 · 무음) · `scripts/.venv/` · `results/dry-*/` | 제외 |

### 시술명 표 (선택)

decisions.json 에 기준이 없는 이름(131 + 뜻 번역 23)은 지금 「기준 없음」으로 시술명 개수에서 빠진다.
언어별 정답 표기 표를 만들면 `config.json names_table.path`(eval/ 기준, 기본 `check/names-by-lang.json`)에 두기만 하면 채점이 쓴다.

```json
{"names": [
  {"name": "제오민", "lang": "zh", "accepted": ["XEOMIN", "思奥美"]},
  {"name": "제오민", "lang": "en", "accepted": ["Xeomin"]}
]}
```

`name` = `data/ko-sentences.json` names 의 한국어 이름 그대로 · `lang` = zh · zh-Hant · yue · ja · en · th ·
`accepted` = 맞음으로 칠 표기 목록(비교는 간체화 · 반각 · 대소문자 · 띄어쓰기 무시). 그 문장 정답 번역문에 accepted 가 하나도 없으면 그 자리는 기준 없음.
