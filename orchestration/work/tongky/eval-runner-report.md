# eval-runner 보고서 — 통키 엔진 평가 스크립트 4개

작업 위치 `para/projects/summer-star/interpret-pwa/eval/`(아래 `eval/`) · 2026-12-09 · 유료 API 호출 0회 · commit/push 안 함.
설계 정본 `eval-plan.html §p3` 대로 만들었다. 설계에 없던 선택 3건은 코디에게 물어 정했다(아래 §0).

## 0. 코디 결정 (ask · 전부 A)

| # | 질문 | 결정 |
|---|---|---|
| Q1 | 시술명 채점 기준 — 240개 이름 중 decisions.json 에 기준이 있는 건 109개(고정 표기 86 + 뜻 번역 23)뿐 | ko→X: 고정 표기(notation) + memo 의 「사용 가능」 현지명. 그 문장 정답 번역문에 고정 표기가 없는 자리(OPEN-1 등), 기준이 없는 131개, 뜻 번역 23개는 「기준 없음」으로 개수에서 빼고 사유에 적는다. X→ko: 원문 forms 로 240개 전부 채점. **언어별 표 파일 경로는 설정 한 곳에 두고**(`config.json names_table.path`, 없으면 기준 없음), 형식은 README 에 적어 둠 |
| Q2 | GPT `audio.output.language` 값 | 앱 코드를 그대로 보낸다(zh · zh-Hant · yue · ja · en · th · ko). 가정으로 표시하고 원본을 보존한다. Soniox: zh-Hant · yue 는 zh 로 받아 s2tw(+激光→雷射) 변환(원본 `translation_raw`). DeepL: 대상 zh-HANT, 원문 zh-Hant→zh, `source_language_mode=fixed` |
| Q3 | GPT 원문 인식(input transcription) | 켬(gpt-realtime-whisper). 비용은 예상 비용의 **별도 칸**(`estimated_cost.transcription_usd`) |

## 1. 만든 · 바꾼 파일

새로 만든 것(`eval/scripts/`):

| 파일 | 내용 |
|---|---|
| `config.json` | 단가 · 동시 한도 · 모델 · 끝점 · 언어 지정 값 · 재시도 · 시술명 표 경로를 한 곳에 둠. 가정한 값은 `*_assumption: true` |
| `requirements.txt` | websockets · opencc-python-reimplemented · pytest (venv `scripts/.venv`, git 제외) |
| `common/` paths · config · env · data · jsonl | 경로, 키 읽기(이름 셋만 읽고 다른 키는 무시, 값 출력 안 함), 입력 로드 · 해시, 원자적 쓰기 |
| `run/__main__.py` | 실행기 진입점(CLI). `--engines --pairs --sentences --run-id --dry-run --parallel` (+ dry-run 시험 옵션 `--time-scale --fake-fail --fake-rate-limit-once`) |
| `run/jobs.py` · `audio.py` · `stream.py` · `record.py` · `usage.py` | 설계 5 「실행기 모듈」 그대로 |
| `run/engines/base.py` · `soniox.py` · `gpt.py` · `deepl.py` · `fake.py` | 모두 같은 인터페이스: connect · send_audio · end · messages · parse · close + check_support · lang_settings. fake 는 진짜 엔진의 언어 규칙과 오디오 형식을 그대로 쓰고, 연결과 결과만 흉내 낸다(지연 · 부분/확정 · 오류 · 429) |
| `score/normalize.py` | 정규화 규칙을 한 파일에 모음: 간체/번체 · 전각/반각 · 라틴 악센트, 숫자(한자 · 한국어 고유어 · 태국 숫자 · 영어/태국 낱말), 단위 표 |
| `score/names.py` · `numbers.py` · `score.py` · `__main__.py` | 시술명 · 수치 · 지연 · 비용 평가 행과 [기계] 사유. 원문 인식 글자 체계 확인(GPT 자동 감지 오인식 표시용)도 붙임 |
| `judge/__main__.py` · `schema.py` · `instructions.md` | `split`(묶음 입력 + 판정 지시문 + schema.json) · `merge`(스키마 검사 → [LLM] 사유로 합침, 사람 확인 행 `human[]`) |
| `report/__main__.py` | summary.json: 엔진 × 쌍 칸 + 엔진 × 방향 묶음 |
| `tests/` 6개 파일 · 28건 | 정규화 · 시술명 · 수치 · 키 검사 · 판정 스키마 · 엔진 3개(로컬 가짜 서버) |

바꾼 것:
- `eval/audio/generate.py` `load_env()`: 이제 `ELEVENLABS_API_KEY` 가 아닌 줄을 건너뛴다(오류를 내지 않고, 값을 읽거나 환경에 넣지도 않음). 그 밖은 그대로.
- `eval/scripts/README.md`: 기존 표는 그대로 두고 「실행법」 절만 덧붙임(설치 · 4단계 명령 · git 표 · 시술명 표 형식).
- `eval/.gitignore`: 다음 경로를 git 에서 뺌 — `results/**/raw/` · `results/dry-*/` · `.cache/`(GPT 변환 음성 · 무음 mp3) · `scripts/.venv/` · `__pycache__/` · `*.tmp` · `.pytest_cache/`.
  `results/dry-*/` 는 내가 추가한 선택이다. 가짜 엔진 결과가 실측 결과와 섞여 추적되지 않게 하려고 뺐다.

## 2. 완료 조건 1~6

| # | 결과 | 명령 · 출력 요약 |
|---|---|---|
| 1 | ✅ | `python -m run --dry-run --run-id eval-check --pairs ko-zh,zh-Hant-ko --sentences F-012,P-032,F-014 --fake-fail P-032:deepl --fake-rate-limit-once F-014:soniox` → 실제 말 속도(0.1초 조각 · 끝 무음 2초)로 2쌍 × 3문장 × 엔진 3 = 18칸. F-014 soniox 는 429 를 흉내 낸 뒤 5초 기다려 재시도해 ok(attempts 2). P-032 deepl 은 오류. 만든 파일: sheet 2 · raw 6 · run.json · usage.json. **재실행 1**(같은 run-id): 「할 것 1 · 건너뜀 2」로 쌍마다 P-032 deepl 만 다시 돌아 ok. **재실행 2**: 「할 것 0 · 건너뜀 3」. 시각 예(ko-zh F-012 · 말 4.56초): 첫 조각 75 ms → 마지막 말 조각 4,576 ms → 무음 끝 6,576 ms |
| 2 | ✅ | `score` → 18행 · `judge split` → 묶음 2(대상 9+9) · 가짜 워커 출력에서 한 항목을 빼면 `merge` 가 「빠진 대상 1: (F-012, deepl)」로 거부(exit 1) · 온전한 출력이면 「합침 18행」 · `report` → summary.json 칸 6. 예: soniox ko-zh 시술명 1.0 · 수치 1.0 · 뜻 1.0. deepl(fake swap_number) 수치 0.5 — 사유 「50 unit 틀림, 결과에는 51 unit」. gpt(fake drop_tail) 뜻 0.0(전부 부분). 따로 `--run-id yue-check --pairs yue-ko,ko-yue`: DeepL 두 칸이 호출 없이 「미지원」으로 남고 score · report 까지 통과 |
| 3 | ✅ | `pytest -q tests` → **28 passed**. 예: 「Ultherapy PRIME」 있음 → 맞음, 없음 → 빠짐(사유 [기계]), 전각 · 대소문자는 같은 표기로 봄. `50 units = 50유닛 = 五十单位 = 五十單位 = 50単位 = 50 ยูนิต = ๕๐ ยูนิต` → 모두 (50, unit). 번체 = 간체(單位 · 雙下巴 · 鋼筋索). 범위(2~3일 · 2到3天 · 두세 번) · 十分 · 第一次 · Re2O 제외 |
| 4 | ✅ (실물 호출 없음) | 세 모듈 머리말에 근거 문서 URL 과 「가정」 목록(§3). 프로토콜 흐름은 로컬 가짜 서버(127.0.0.1 임시 포트)로 시험함. 서버 메시지는 공식 문서 예시 모양을 따름. Soniox(설정 · Bearer · 빈 프레임 끝 · finished · 429 → 재시도 분류) · GPT(session.created → update → updated · append · session.close → closed · raw 에서 오디오 바이트는 길이로) · DeepL(세션 본문 · ?token= · concluded/tentative · end_of_stream) |
| 5 | ✅ | `tests/test_env_keys.py`: 임시 .env 에 `ELEVENLABS_API_KEY` 와 SONIOX · OPENAI · DEEPL · OTHER 를 같이 둠 → `load_env()` 가 ElevenLabs 값만 돌려주고 다른 키는 환경에 넣지 않음. ElevenLabs 키가 없으면 지금처럼 오류. 검사 함수만 불렀고 요청 함수는 부르지 않았다 |
| 6 | ✅ | 작업 전후로 `data/*` · `audio/manifest.json` · `voice-config.json` · `validation.json` sha256, `audio/**/*.mp3` 1,218개의 이름 · 크기, `raw/ review/ check/ engine/` 전 파일 sha256 을 비교 → **1,247줄 동일** |

그 밖: 4개 모두 `--help` 가 됨. 결과 파일에 Authorization · Bearer · api_key 문자열이 없음(grep). `eval/.env` 는 키 이름이 있는지만 봤다.

## 3. 엔진 모듈별 「문서에 없음 / 가정」

**Soniox**(`run/engines/soniox.py`)
- 설정: stt-rt-v6, `audio_format: auto`(mp3 그대로), `language_hints: [원문]` + `language_hints_strict: true`, `translation: one_way target_language`. 끝점은 운영과 같음(2000 ms / -0.3). context 와 agent text 는 끔. `client_reference_id = <실행ID>:<쌍>:<문장>`.
- 가정: zh-Hant · yue 는 지원 목록에 없음 → 운영처럼 zh 로 보내고, 대상이면 s2tw(+激光→雷射) 변환. 원문이 yue 일 때 hints=["zh"] strict 로 어떻게 처리되는지는 문서에 없음.
- 가정: `<fin>` · `<end>` 특수 토큰은 번역 문장에서 뺀다(번역 토큰에 붙는지 문서에 없음).
- 가정: mp3 를 바이트 비례로 0.1초씩 잘라 보내고, 같은 설정의 무음 mp3 를 이어 붙인다(조각 경계 조건이 문서에 없음).
- 예상 비용은 $0.12/시간만 계산함(토큰 과금 제외 — 사전 끔이라 context 없음).

**GPT**(`run/engines/gpt.py`)
- 가정: `audio.output.language` 허용 값이 문서에 없음(Q2).
- 가정: 번역 텍스트의 「확정」 이벤트가 없음 → 덧붙이기만 하는 `output_transcript.delta` 를 하나하나 확정으로 본다. 마지막 확정 시각 = 마지막 델타를 받은 때, 끝 = `session.closed`.
- 문서에 없음: 동시 세션 수 → config 10(가정). 레이트 리밋 오류 코드 이름 → `error.code` 에 rate_limit 이 들어가면 429 로 본다(가정). 무음 · 세션 시간 과금 방식.
- 0.1초 조각: 문서는 200 ms 를 권장하고, 더 짧으면 서버가 모아 쓴다고 함 → 설계대로 0.1초로 보냄.

**DeepL**(`run/engines/deepl.py`)
- 문서에 없음: 분당 단가 · 세션마다 1분 올림 여부 → 예상 비용 null(사유 「단가 문서에 없음」). 동시 세션 한도 → config 10(가정).
- 가정: Pro 끝점(api.deepl.com) — Voice API 는 Free 제외(문서 overview). 확정 = concluded 를 순서대로 이음, 끝 = end_of_stream.
- yue 두 방향은 호출하지 않고 「미지원」(문서 언어 목록 · enum 에 없음). th 는 원문 지정(fixed).

## 4. usage(계정 사용량) 조회 가능 여부

| 엔진 | 방법 | 상태 |
|---|---|---|
| Soniox | `GET https://api.soniox.com/v1/usage-logs` — 요청마다 `cost_usd`. 우리 `client_reference_id` 접두어(`<실행ID>:<쌍>:`)로 합산 | **구현** — 실제 금액 · 회당 비용이 자동으로 나옴. 로그가 늦게 쌓이면 다시 조회해야 할 수 있음(지연 시간 문서에 없음) |
| DeepL | `GET https://api.deepl.com/v2/usage` — `products[] speechToText` 의 `api_key_unit_count`(분) | **구현(분만)** — 쌍 전후 분 차이(`minutes_delta`). 금액은 단가가 없어 `manual_actual_cost_usd` 에 수동 입력 |
| GPT | 조직 usage · costs API 는 admin 키(`OPENAI_ADMIN_KEY`)가 필요(문서) | **수동 입력** — 평가는 OPENAI_API_KEY 만 읽으므로 대시보드 금액을 `manual_actual_cost_usd` 에 적는다 |

수동 칸을 채운 뒤 `report` 를 다시 돌리면 실제 회당 비용이 나온다.

## 5. 키 받은 뒤 코디가 할 실물 1회 시험

```sh
# 0) eval/.env 에 SONIOX_API_KEY · OPENAI_API_KEY · DEEPL_API_KEY 를 넣는다(ELEVENLABS 줄이 있어도 됨)
cd para/projects/summer-star/interpret-pwa/eval/scripts
.venv/bin/python -m pytest -q tests                      # 28 passed 확인

# 1) 세 엔진 × 1문장 × 1쌍 — 예상 ≈ $0.005(Soniox $0.0002 · GPT $0.003+원문 인식 $0.0015 · DeepL 단가 미상)
.venv/bin/python -m run --run-id live-1 --pairs ko-zh --sentences F-012
#    확인: results/live-1/sheet/ko-zh.jsonl 세 칸 status ok · translation · times_ms · recognized_source
#          results/live-1/raw/ko-zh/*.jsonl 이벤트 이름이 모듈 parse 와 맞나(특히 GPT 확정 · Soniox <fin>/<end> · DeepL concluded)
#          results/live-1/usage.json — Soniox cost_usd · DeepL minutes_delta(세션마다 1분 올림인지 여기서 보임)

# 2) GPT 출력 언어 값(Q2 가정) · Soniox/DeepL 번체 · 태국어 확인 — 1문장씩
.venv/bin/python -m run --run-id live-1 --pairs ko-zh-Hant,ko-yue,ko-th,yue-ko --sentences F-012

# 3) 이어서 채점 사슬 시험
.venv/bin/python -m score --run-id live-1 && .venv/bin/python -m judge split --run-id live-1
#    (judge/input/*.md 를 Claude Code 가 판정 → judge/output/*.json) → merge → report
.venv/bin/python -m judge merge --run-id live-1 && .venv/bin/python -m report --run-id live-1
```

1)에서 이벤트 모양이 가정과 다르면 해당 엔진 모듈의 `parse()` 만 고치면 된다(record · score 는 공통 이벤트만 본다).

## 6. 남은 것 · 주의

- 시술명 「기준 없음」이 언어마다 약 200자리 남는다(이름 131 + 뜻 번역 23 + 현지명 확정 자리). 언어별 표(`check/names-by-lang.json`, 형식은 README)가 생기면 다시 돌리지 않고 `score` 만 다시 하면 채점된다.
  - 이 표 파일을 `check/` 에 둘지는 정해야 한다. `check/` 는 이번 작업에서 수정 금지 폴더였다.
- 시술명 「틀림」은 memo 에 「사용 안 함」으로 적힌 별칭이 보일 때만 기계로 가린다. 다른 이름으로 바꿔 말한 경우는 「빠짐」으로 잡히고, 뜻 판정(LLM)과 사람 확인이 본다.
- 수치 추출은 이 174문장(수치가 있는 32문장)에 맞춰 단위 표를 맞췄다. 광둥어 「三個位」(부위) 같은 몇 개는 잡지 못해 그 수치는 채점 대상에서 빠진다. 결과 쪽에서 더 잡힌 수치는 감점하지 않는다.
- `results/dry-eval-check` · `results/dry-yue-check` 는 완료 조건 확인용 가짜 결과이고 git 에서 빠져 있다. 지워도 된다.
