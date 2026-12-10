# 보고 — 2차 튜닝 실행기(eval-tuning) · 실물 시범 pilot-2

2026-12-10 · 발주서 `orchestration/work/tongky/eval-tuning-brief.md` · 작업 위치 `para/projects/summer-star/interpret-pwa/eval/`(아래 경로는 eval/ 기준)
· full-2 본 실행은 하지 않음 · commit/push 안 함 · GPT · ElevenLabs 호출 0

## 0. 한눈에

- `--condition soniox-3,deepl-2,deepl-3` 로 2차를 돌리고, 안 주면 1차와 똑같이 돈다. 시험은 **100개 통과**(기존 53 + 새 47).
- pilot-2(12쌍 × 2문장 × 조건 3 = 72칸): **ok 64 · 미지원 6(규칙대로) · 오류 2**.
  - **오류 2 = th-ko soniox-3.** Soniox 가 `Context is too long: 8177 tokens, the maximum is 8000 tokens` 로 거절했다(context 20,174자). 발주서대로 줄이지 않았고, 실행은 그 자리에서 멈췄다(exit 2). th-ko 는 마지막 쌍이라 나머지 11쌍은 다 돌았다. **full-2 전에 정할 것 ①.**
  - ko-th deepl-3 은 처음에 `/v2/translate` 400(`Target language doesn't support custom_instructions.`)이 났다. 문서 언어 표에는 th 가 ✓ 인데 실제로는 거절한다. yue 와 같이 **th 대상은 지시 없이** 가도록 고친 뒤(conditions.json) 그 2칸만 다시 돌려 통과했다. **사후 확인 요청 ②.**
- 그 밖에 받아들여진 것: Soniox context 14.8~19.7천 자(6.2~7.2천 토큰) 11쌍 전부, DeepL spoken terms(278~300자) · glossary(v3 · 8쌍), Voice **대상 없는 받아쓰기 세션**, `/v2/translate` 텍스트 **YUE**(ko-yue 광둥어 출력).
- **회당 실제 비용(Soniox ③)은 문장 단위로 잡힌다**: 중앙 **$0.0266**(범위 $0.0254~0.0295). 그중 context 입력 토큰이 약 98%다. 1차 실제 회당 $0.00047 의 약 57배.
- 지연(중앙, 22·20·22칸): soniox-3 첫 반응 2.72초 · 완료 0.72초 → 1차 같은 문장(2.74 · 0.72)과 차이 없음. context 를 넣어도 연결은 0.51초(1차 0.58~0.98). deepl-2 는 4.04 · 1.43(1차 deepl 4.42 · 1.91), deepl-3 은 4.97 · 2.54(받아쓰기 확정 1.25 + 번역 1.27).

## 1. 바꾼 · 만든 파일 (eval/ 기준)

### 준비물(tuning/)
| 파일 | 무엇 |
|---|---|
| `tuning/lexicon.json` | **lexicon-2** — lexicon-1 631줄은 그대로(JSON 비교 동일), 끝에 10줄 추가(`s1-001`~`010` · type `상담어` · `made: worker` · `from: ["survey-1-select"]`): 국산 · 볼 패임 · 붓기(별칭 부기) · 다운타임 · 자가혈 키트 · 열감 · 팁 자국 · 전후 사진 · 근막층 · 오돌토돌. 7개 언어 대표 = 그 문장 정답 번역문 표기 |
| `tuning/prompt.json` | 운영 칸(general · text) 그대로 + `tuning_additions.text` 1줄: 「Keep numbers, units, counts, and durations exactly as spoken, without changing or omitting them.」 |
| `tuning/conditions.json` (새) | 조건 정의 한 곳 — soniox-3 · deepl-2 · deepl-3 (엔진 모듈 · 후보 파일 · 칸 규칙 · 300자 · th/yue glossary 불가 · zh-Hant glossary 코드 · translate 값 · 미지원 쌍) |
| `tuning/scripts/survey.py` | 새 갈래 `상담어` 를 부위 · 고민처럼 LLM 사유에서 맞춤 · `--data-out` 옵션(survey-1-data.json 보존) |
| `tuning/candidates/*.json` (23 다시 생성) | `survey.py --rank-from select --data-out survey-2-data.json` · lexicon-2 기준. ① = 고르는 쪽 87문장 실패만 |
| `tuning/survey-2-data.json` (새) | 위 생성의 원자료(survey-1-data.json 은 안 건드림) |
| `tuning/split-1.json` | 같은 seed 로 다시 쓰임 — **바이트 동일**(cmp 확인) |
| `tuning/deepl-resources.json` (새 · 시범) | DeepL spoken terms · glossary id · 해시 · 개수(키 없음) |

lexicon-2 에서 **뺀 A-4 말**(고르는 쪽에 나왔지만): 활용형 꺼짐 · 처지는 · 차오르다(lexicon-1 줄의 별칭 자리 → 「lexicon-1 줄 수정 금지」라 못 넣음) · 단위 cc · 킬로줄(→ 숫자 지시로) · 일반어 사우나 · 음주(survey-1 「참고」). 확인 쪽에만 나온 말(마취 크림 · 캐뉼라 · 작은 점 · 니들 고주파 · 보철 · 묶음 등)은 규칙대로 뺌.

### 실행기(scripts/)
| 파일 | 무엇 |
|---|---|
| `run/conditions.py` (새) | 조건 × 쌍 → 엔진 형식 값(순수 함수). Soniox context 4칸 + 크기 · spoken terms(후보 순서 · 300자 넘는 첫 줄에서 멈춤 · 중복/공백/제어문자 검사) · glossary(th/yue 없음 · zh-Hant→zh) · translate 값. 넣은 줄 id(인식 · 번역) 기록 |
| `run/deepl_resources.py` (새) | `POST /v3/spoken-terms` · `POST /v3/glossaries`(TSV) — 내용 해시로 재사용(GET 으로 살아 있나 확인) |
| `run/engines/deepl3.py` (새) | DeepL ③ — Voice(대상 없이) 받아쓰기 → 원문 확정 조각을 문장부호까지 모아 `/v2/translate` · 일꾼 하나가 순서대로 · 조각마다 시각(stages) |
| `run/engines/base.py` · `soniox.py` · `deepl.py` · `fake.py` · `__init__.py` | `tuning` 인자 · `extra_record()` · Soniox context + 400/invalid_request = fatal · DeepL 세션에 spoken_terms_id · glossary_ids · 400 메시지 기록 · fake 가 조건 · 단계 흉내 |
| `run/__main__.py` | `--condition` · `--refresh-usage` · 칸(Unit) = 엔진 또는 조건 · 키/동시 한도는 vendor 단위 · 쌍 시작 전 조건 값 준비 → `results/<ID>/conditions/<조건>/<쌍>.json` + run.json 요약 · fatal 이면 기록 후 exit 2 |
| `run/stream.py` · `record.py` | 엔진에 t_ref 전달 · 원문 확정 시각(first/last_src_final) · 기록지 `split` · 칸에 tuning/stages |
| `run/usage.py` | Soniox 요청 단위(`<실행ID>:<쌍>:<문장>:<조건>`) · DeepL 계정 분 + 번역 글자(쌍 단위) |
| `score/score.py` | 칸 = 조건 이름 · `split` · `condition` · `names.items[].in_lexicon(+fields · lexicon_id)` · `cost.actual_usd` · `latency.stages` |
| `report/__main__.py` | `--split select|check` · `names_in_lexicon` · `latency_stages` · 행 단위 실제 비용 |
| `config.json` | DeepL translate/spoken-terms/glossary URL · translate 언어 값 · Soniox usage_wait_sec 90 · fake 조건 변형 |
| `tests/test_tuning.py` (새) · `README.md` | 시험 47개 · 2차 사용법 |

judge 는 고칠 데 없었다(행 키가 이미 `쌍|문장|칸` — 칸 이름이 조건이면 그대로 돎 · dry-run 에서 split/merge 확인).

### 실행 중 바꾼 설계 두 가지(실물 근거)
1. **deepl-3 번역 단위 = 문장.** 처음에는 발주서 「확정 조각마다」로 짰다. 그런데 Voice 의 `concluded` 조각이 **낱말 단위**(「자가세안하고」 · 「오셨어요?」)로 와서, 조각마다 번역하면 뜻이 깨졌다(ko-zh F-001: 「请用粉扑轻轻涂抹」). 그래서 발주서의 다른 선택지 「문장 끝에」로 바꿨다 — 조각을 모아 문장부호(. ? ! 。 ？ ！)에서 한 번, 끝에 남은 것을 한 번 번역한다. `conditions.json translate.per = sentence`(segment 도 값으로 남겨 둠). 그 첫 칸은 지우고 다시 돌렸다(옛 칸은 코디 워크트리 밖 스크래치에만 있음).
2. **th 대상 custom_instructions 뺌** — 위 ②.

## 2. 시험

`cd eval/scripts && .venv/bin/python -m pytest -q tests` → **100 passed**(기존 53 그대로 통과).

새 `tests/test_tuning.py` 47개:
- **단어집 뽑기(Soniox)**: 12쌍 모두 terms 는 원문 언어 표기만(ko→X = ko 이름 · X→ko = 현지 표기 + aliases · zh-Hant/yue 는 간체), translation_terms 는 그 방향 대표 → 대표(별칭 없음 = 규칙 4), 중복 없음 · 크기 = 공백 없는 JSON(규칙 1) · 자기 매핑은 ① 줄만(규칙 3 절충) · 프롬프트 = 운영 general 3 + text 4 + 숫자 지시 1. 조건이 없으면 context 도 없다.
- **DeepL**: spoken terms 300자 자르기(11쌍 — 300 이하 · 후보 순서 · 넘는 첫 줄에서 멈춤 · 원문 언어 표기만 · 문서 형식 검사) · zh-Hant 원문은 번체 그대로 · glossary 는 ko-th · th-ko · ko-yue 에서 없음 · 방향과 코드(zh-Hant → zh) · custom_instructions 300자 이하 · yue/th 대상은 지시 없음 · 미지원 쌍.
- **엔진 값**: deepl-2 세션 body 에 spoken_terms_id · glossary_ids · deepl-3 은 대상 없음 + spoken terms 만, translate body(ZH · KO · glossary_id · quality_optimized · 지시 5 · context) · Soniox invalid_request 는 context 가 있을 때만 fatal.
- **deepl-3 흐름(로컬 가짜 서버)**: 확정 조각 3개 → 문장부호에서 모아 2번 번역 · 순서 · 단계 시각 · 과금 글자 · 대상 없는 세션 400 이면 대안 대상.
- **fake 로 조건 3개 끝까지**: 기록지 칸 3개 · split 칸 · run.json 조건 값(lexicon-2 · split-1 · 글자 수 · glossary None) · ko-yue deepl-2 미지원 / deepl-3 ok · stages · score 의 in_lexicon · split. **조건 없음 = 1차 칸 · split 없음 · tuning 없음.**
- dry-run 으로 judge split → merge → report 까지 조건 이름으로 도는 것도 확인했다(시험 디렉터리는 지움).

## 3. 시범 pilot-2 결과

명령: `python -m run --run-id pilot-2 --condition soniox-3,deepl-2,deepl-3 --sentences 2 --parallel 3` → `python -m score --run-id pilot-2` · `python -m report --run-id pilot-2`.
문장 F-001(select) · F-002(check). 결과는 `results/pilot-2/`(sheet · conditions · run.json · usage.json · scores.json · summary.json) · 로그 `results/pilot-2.log`.

### 3-1 쌍별 — context · 받아들여짐 · 지연(ms) · 실제 비용 (값은 F-001 / F-002)

| 쌍 | soniox-3 context 자 → 입력 토큰 | 받아들여짐 | soniox-3 첫 반응 · 완료 | soniox-3 회당 실제 $ | deepl-2 spoken 자 · glossary 줄 | deepl-2 첫 · 완료 | deepl-3 첫 · 완료 |
|---|---|---|---|---|---|---|---|
| ko-zh | 14,927 → 6,308 | ○ | 2722/2614 · 836/724 | 0.02571 / 0.02562 | 299 · 300 | 3845/3309 · 1403/1321 | 4965/4518 · 2585/2450 |
| ko-zh-Hant | 14,898 → 6,298 | ○ | 2752/2628 · 867/724 | 0.02567 / 0.02557 | 299 · 298 | 3778/3239 · 1293/1313 | 5076/4322 · 2687/2558 |
| ko-yue | 14,818 → 6,249 | ○ | 2725/2629 · 839/722 | 0.02547 / 0.02538 | 미지원(규칙) | — | 4722/4151 · 2526/2326 (glossary · 지시 없음) |
| ko-ja | 15,367 → 6,617 | ○ | 2722/2620 · 916/770 | 0.02697 / 0.02687 | 297 · 313 | 3736/3324 · 1443/1286 | 4845/4350 · 2477/2438 |
| ko-en | 17,525 → 6,551 | ○ | 2722/2675 · 857/802 | 0.02669 / 0.02660 | 294 · 307 | 3845/3379 · 1485/1513 | 4797/4389 · 2454/2417 |
| ko-th | 17,306 → 6,986 | ○ | 2724/2646 · 874/774 | 0.02844 / 0.02838 | 296 · 없음(th) | 3844/3391 · 1545/1499 | 4786/4193 · 2334/2374 (지시 없음 — ②) |
| zh-ko | 14,947 → 6,440 | ○ | 3216/2931 · 470/542 | 0.02634 / 0.02617 | 295 · 265 | 7203/6188 · 1622/1289 | 5577/4977 · 2578/2300 |
| zh-Hant-ko | 15,274 → 6,668 | ○ | 2730/2948 · 514/582 | 0.02725 / 0.02710 | 278 · 269 | 6767/5836 · 1606/1320 | 5092/4991 · 2716/2320 |
| yue-ko | 15,058 → 6,373 | ○ | 2648/3124 · 598/603 | 0.02589 / 0.02591 | 미지원 | — | 미지원 |
| ja-ko | 16,422 → 7,240 | ○ | 2530/3512 · 372/359 | 0.02947 / 0.02942 | 300 · 291 | 5977/4279 · 1300/1314 | 8345/8311 · **5527/5858** |
| en-ko | 19,650 → 6,987 | ○ | 3449/3240 · 339/550 | 0.02851 / 0.02839 | 278 · 292 | 4731/4236 · 1834/1417 | 5919/5212 · 2783/2618 |
| th-ko | 20,174 → **8,177** | **✗ invalid_request** | — | (로그 $0 · 0 토큰) | 290 · 없음(th) | 7777/6158 · 2935/3621 | 10703/9646 · 4003/4147 |

- **Soniox 한도는 토큰 8,000 이 실제로 걸린다**(문서 값과 같다). 글자/토큰 비는 2.2~2.8(en-ko 2.81 · ko-en 2.68 · th-ko 2.47 · ja-ko 2.27 · ko-zh 2.37). 운영 기록 「2.2~2.5만 자 통과」는 언어 구성이 달라 그대로 옮길 수 없다. 1만 자(문서 근사치)보다는 넉넉하다.
- **context 가 첫 반응을 늦추는가**: 같은 문장 1차 Soniox 중앙 첫 반응 2,736 · 완료 720 → soniox-3 2,723 · 723. 연결 열림도 0.46~0.70초(1차 0.58~0.98). 이 규모에서는 지연 비용이 보이지 않는다.
- **usage logs 지연**: 쌍이 끝나고 Soniox 요청 로그가 올라오기까지 쌍마다 수십 초가 걸렸다(실행기는 문장 수가 찰 때까지 최대 90초 기다림 · 11쌍 모두 다 잡힘).

### 3-2 deepl-3 단계별 지연 (중앙 · 22칸)
- 받아쓰기 확정(말 끝 → 마지막 원문 확정) **1,252 ms** · 번역(마지막 원문 확정 → 마지막 번역 응답) **1,268 ms** → 완료 2,542 ms(deepl-2 1,430 보다 약 1.1초 느림). 칸마다 `stages[]` 에 조각별 원문 확정 · 요청 · 응답 시각과 번역 왕복이 있다.
- **ja-ko 만 번역 단계가 4.2~4.6초**로 튀었다(다른 쌍은 1.1~1.6초). 원인은 아직 모른다(quality_optimized ja→ko 로 보이지만 확인 안 함). full-2 에서 같은 모양이 나오는지 볼 것.
- th-ko 는 문장부호가 없어 조각이 끝에 한 번에 번역됐다(segments 1) → 받아쓰기 확정 2.5초.
- Voice 를 **대상 없이** 연 세션이 받아들여졌다(`voice_targets_used: []` · 대안 대상은 안 썼다).

### 3-3 단어집 적용 흔적
- **들어간 것은 확인했다.** DeepL 자원은 `POST` 201 → `GET` 200 으로 확인했고, 세션도 그 id 로 400 없이 열렸다(spoken terms 11 · glossary 8 — deepl-2 와 deepl-3 은 내용이 같아 해시로 같은 자원을 썼다). zh-Hant 대상 glossary 는 뿌리 코드 `zh` 로 만들어 ZH-HANT 번역(Voice · translate)에 400 없이 걸렸다.
- **효과는 이 두 문장으로 못 본다.** F-001 · F-002 에는 시술명이 없다(채점 이름 0). 걸린 흔적은 en-ko soniox-3 의 인식 term 「RF」 하나뿐이다. 「적용됐나」는 full-2 의 `in_lexicon` 칸(이름마다 그 조건 · 쌍 단어집에 들어갔나 · 인식/번역)으로 본다. 시범 범위를 넘는 유료 호출은 하지 않았다.

### 3-4 회당 실제 비용
- **Soniox ③**: 문장 단위로 `usage.json pairs.<쌍>.soniox-3.requests.<문장>` = 입력 텍스트(context) 6.2~7.2천 토큰 · 오디오 58~87 · 출력 60~106 토큰 · `cost_usd`. scores 의 `cost.actual_usd` 와 summary 의 `actual_per_run_usd` 에 실제값이 들어간다. 22회 합 $0.592.
  - **full-2 예상**: 11쌍 × 174 × ≈$0.027 ≈ **$52**(th-ko 를 ①에서 살리면 +≈$5).
- **DeepL ② · ③**: 분당 단가가 문서에 없어 **단가 미정** 그대로 두었다. 쌍마다 계정 차이(`pairs.<쌍>.deepl` — deepl-2 · 3 합, 같은 키로 동시에 돌아 조건별로 나눌 수 없다)는 시범 전체 Voice **6분**(기간 합계 올림 숫자) · 번역 **1,033자**다. deepl-3 은 문장마다 `translate_billed_characters`(응답 `billed_characters`)가 정확히 잡힌다. 요청마다 `X-DeepL-Reporting-Tag = <실행ID>:<쌍>:<문장>:<조건>` 을 달았지만, 태그별 조회는 Admin API 키나 계정 CSV 가 있어야 한다(문서).

## 4. 문서에 없음 · 가정 · 실물로 확인한 것

| 항목 | 상태 |
|---|---|
| Soniox context 한도 | 문서 8,000 토큰 = **실물 같음**(8,177 거절 메시지) |
| Soniox context 과금 단위 | **세션마다** 입력 텍스트 토큰이 붙는다 — 실물 usage logs 로 확인 |
| DeepL Voice 대상 없는 세션 | 문서에 없음 → **실물 OK** |
| DeepL glossary zh-Hant | 문서끼리 다름 → 안내 문서대로 뿌리 `zh` 로 만들어 ZH-HANT 에 적용 — **실물 OK**(`zh-Hant` 코드로 만드는 것은 시험 안 함) |
| DeepL custom_instructions 대상 th | 문서 표 ✓ ↔ **실물 400** → 지시 없이(②) |
| DeepL 텍스트 YUE 대상 | 문서 표 → **실물 OK**(광둥어 구어 출력) · glossary · 지시 없음 |
| DeepL Voice 확정 조각 크기 | 문서에 없음 → 실물은 낱말 단위 → 번역 단위 = 문장(가정: 문장부호로 끊음 · 태국어는 끝에 한 번) |
| 번역 조각 잇기 | 가정 — zh · zh-Hant · yue · ja 대상은 붙이고, 그 밖은 띄어쓰기 하나 |
| /v2/translate 언어 값 | EN-US(EN 은 옛 값) · ZH-HANS · ZH-HANT · YUE · 원문 zh-Hant → ZH |
| spoken terms 가 실제로 인식에 걸리는지 · Aure v2 | 이번 두 문장으로는 판단 불가(시술명 없음) → full-2 in_lexicon |
| DeepL 분당 단가 · 조건별 분 | 문서에 없음 · 같은 키로 동시에 돌아 나눌 수 없음 → 단가 미정 |
| usage logs 지연 | 문서에 없음 · 실물 수십 초 → 대기 상한 90초 + `--refresh-usage` |

## 5. 코디가 정할 것 (full-2 전)

1. **th-ko soniox-3 context 8,177 토큰 > 8,000.** 지금 그대로 돌리면 th-ko 첫 문장에서 멈춘다(마지막 쌍이라 앞 11쌍은 끝난 뒤). 선택지(제 추천은 a):
   a. th-ko 후보를 8,000 토큰 안으로 자른다 — ③(나머지 시술명) 뒤쪽 줄부터 약 0.5천 자. 한 쌍만 「후보 전부」가 아니게 된다.
   b. th-ko 를 soniox-3 없이 돌린다(그 칸 오류/결측).
   c. 규칙 (4)/(3)를 th-ko 에서만 더 줄인다(설계 변경).
   — 정해 주면 `conditions.json` 에 값으로 넣겠다(지금은 아무 자르기 장치가 없다 · 조용히 줄이지 않음).
2. **ko-th deepl-3 custom_instructions 뺌**(실물 400) — 사후 승인 부탁. 다른 길(그 쌍 deepl-3 을 미지원 처리)도 있다.
3. deepl-3 번역 단위를 「문장」으로 바꾼 것(3-2 · 실물 근거) — 사후 승인 부탁.

## 6. 코디가 돌릴 full-2 명령

```sh
cd para/projects/summer-star/interpret-pwa/eval/scripts
# (위 ① 결정 반영 뒤) 실행 — 12쌍 × 174 × 조건 3. --parallel 5 = DeepL 세션 최대 10(② · ③ 각 5) · Soniox 5
.venv/bin/python -m run --run-id full-2 --condition soniox-3,deepl-2,deepl-3 --parallel 5
#   끊기면 같은 명령 다시(끝난 칸 건너뜀). 멈춤(exit 2) = Soniox context 거절 — 로그 마지막 줄 확인
#   Soniox 로그가 늦게 찬 쌍(usage.json note)이 있으면:
.venv/bin/python -m run --run-id full-2 --refresh-usage
.venv/bin/python -m score --run-id full-2
.venv/bin/python -m judge split --run-id full-2            # → results/full-2/judge/input/<쌍>.md · 워커 판정 → judge/output/<쌍>.json
.venv/bin/python -m judge merge --run-id full-2
.venv/bin/python -m report --run-id full-2                 # 전체 → summary.json
.venv/bin/python -m report --run-id full-2 --split check   # 최종 점수(확인 쪽 87) → summary-check.json
.venv/bin/python -m report --run-id full-2 --split select  # 고르는 쪽 → summary-select.json
```

- 시간 근사: 문장당 약 16초(말 + 무음 + 수신) · 쌍마다 usage 대기 최대 90초 → --parallel 5 면 쌍당 약 10분 · 12쌍 약 2시간.
- 비용 근사: Soniox ≈ $52(+th-ko) · DeepL Voice 분 ≈ 1차 2쌍 몫(조건 둘) · 번역 글자 ≈ 174 × 10쌍 × 40~110자.
- `tuning/deepl-resources.json` 의 자원은 재사용된다. 후보 · lexicon 이 바뀌면 해시가 달라져 새로 만든다.

## 7. 남은 것

- 위 5장 ① ~ ③ 결정 · full-2 실행 · judge 판정 · 4탭 반영(코디).
- 1차 실행기 동작은 바꾸지 않았다(조건 없이 돌리면 같은 칸 · 같은 설정). 다만 기록지 `times_ms` 에 원문 확정 시각 2칸(first/last_src_final)이 새로 붙고, scores 행에 `split` · `condition` 칸이 붙는다. full-1 결과물은 손대지 않았다(score 도 다시 돌리지 않음).
- 생성된 DeepL 자원(spoken terms 11 · glossary 8)은 계정에 남아 있다(지우지 않음).
