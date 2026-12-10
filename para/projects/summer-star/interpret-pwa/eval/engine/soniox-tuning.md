# Soniox — 설정 대조 · 튜닝 손잡이

조사 2026-12-10 · 도구 Soniox 문서 MCP `https://docs.soniox.com/api/mcp/mcp`(`soniox_read_page` · `soniox_search_docs`)
· 출처 URL 은 모두 `https://docs.soniox.com` 아래 경로. 문서에 없는 것은 「문서에 없음」.
Soniox API 는 호출하지 않았다(문서만). 요금 숫자는 `soniox.com/pricing` 에 있고 문서 MCP 에는 없다 — [soniox.md](soniox.md) §5(2026-12-09 조사) 값을 옮겼고 이번에 다시 확인하지 않았다.

**읽은 코드**
- 실행기: 이 레포 `eval/scripts/run/engines/soniox.py` · `eval/scripts/config.json` 의 `engines.soniox`
- 운영: `kknaksss/interpret-pwa` **origin/main `56e43a0`**(#15 · 시드 `2026-11-16.11`) — `git fetch` 뒤 `git show` 로만 읽음. 로컬 HEAD `17c26b5` 는 낡아서 쓰지 않음
  - `back/app/service/interpret/soniox.py` · `langs.py` · `chinese.py` · `session.py` · `turn.py` · `back/app/service/glossary.py` · `back/seed/glossary.json` · `back/tests/test_context.py`

---

## ① 대조 표

판정: **같음** = 문서대로 · **다름** = 문서 권장/정의와 다름 · **빠짐** = 문서에 있는데 안 씀(쓸 만한 것만) · **문서에 없음** = 문서로 판정 불가.

| 설정 | 문서 | 실행기 | 판정 | 운영(56e43a0) | 판정 |
|---|---|---|---|---|---|
| 모델 | 실시간 활성 모델은 `stt-rt-v6` 하나. v5 는 2026-12-15 제거 후 v6 로 자동 연결 (`/stt/models`) | `stt-rt-v6` | 같음 | `stt-rt-v6` | 같음 |
| 인증 | 연결과 함께(Authorization 헤더). 시작 메시지의 `api_key` 는 폐기 예정, 2027-01-15 부터 거절 (`/api-reference/stt/websocket-api`) | Bearer 헤더 | 같음 | Bearer 헤더 | 같음 |
| 오디오 | `auto`(컨테이너 자동 인식) 또는 raw(`pcm_s16le` 등 + `sample_rate` · `num_channels` 필수) (`/stt/rt/real-time-transcription#audio-formats`) | `auto` + mp3 | 같음 | `pcm_s16le` 16 kHz mono | 같음 |
| 번역 방향 | `one_way`(target_language) · `two_way`(language_a/b) (`/translation/stt-translation`) | `one_way` · 대상 하나 | 같음 | `two_way` ko ↔ L | 같음 |
| `language_hints` | 편향일 뿐 제한 아님. 짧은 목록이 낫다 (`/stt/concepts/language-hints` · `/stt/concepts/context#voice-agents`) | `[원문 하나]` | 같음 | `["ko", L]` | 같음 |
| `language_hints_strict` | 알려진 한 언어에 쓰라. **한 언어일 때 가장 안정적**, 여러 언어면 견고성이 떨어짐. best-effort (`/stt/concepts/language-restrictions`) | `true` · 한 언어 | 같음 | 안 씀 | 같음(two_way 라 두 언어 — 문서도 이 경우 strict 비권장) |
| `enable_endpoint_detection` | 끝점에서 확정 + `<end>`. 일찍 확정할수록 인식 정확도가 조금 떨어짐 (`/stt/rt/endpoint-detection`) | `true` | 같음 | `true` | 같음 |
| `max_endpoint_delay_ms` | 500~3000 · 기본 2000 (같은 곳) | 2000 | 같음(기본값) | 2000 | 같음(기본값) |
| `endpoint_sensitivity` | -1.0~1.0 · 기본 0.0 · 음수는 「끝점이 너무 이를 때 · 느린 화자」용으로 문서에 나온 값 (같은 곳) | -0.3 | 같음(문서 예시값) | -0.3 | 같음 |
| `endpoint_latency_adjustment_level` | 0~3 · 기본 0. **음수 sensitivity 와 0 보다 큰 값을 같이 쓰지 말라** (같은 곳) | 안 보냄(= 0) | 같음 | 안 보냄(= 0) | 같음 |
| 끝 처리 | **빈 텍스트 프레임**이 끝. 빈 바이너리 프레임은 끝이 아님. `finished` 응답까지 읽어야 함 (`/api-reference/stt/websocket-api#ending-the-stream`) | `send("")` → `finished` 까지 읽음 | 같음 | `send("")` → `finished` 까지 읽음 | 같음 |
| 수동 확정 | `{"type":"finalize"}` → `<fin>`. 말 끝난 뒤 **약 200 ms 무음을 보낸 다음** 부를 것 · 너무 자주 금지 (`/stt/rt/manual-finalization`) | 안 씀 | 같음 | 씀(말하던 것 확정) | 문서에 없음 · 200 ms 무음 조건 지키는지 코드로 판정 못 함 → 실물 |
| 특수 토큰 | `<end>` · `<fin>` 은 늘 final (같은 두 곳) | 번역문에서 뺌 | 같음 | `turn.py` 가 끝 토큰을 따로 셈 | 같음 |
| 화자 분리 | `enable_speaker_diarization`. 끝점 감지 · 수동 확정은 분리 정확도를 떨어뜨림 (`/stt/concepts/speaker-diarization` · `/stt/rt/endpoint-detection`) | 안 씀 | 같음(평가에 불필요) | 안 씀 | 같음(쪽은 `language` 로 가름) |
| 언어 식별 | `enable_language_identification: true` 면 토큰마다 `language` (`/stt/concepts/language-identification`). 번역 토큰 형식에도 `language` · `source_language` 칸이 정의됨 (`/translation/stt-translation#token-format`) | 안 씀 | 같음(`translation_status` 만 씀) | **안 켬** · 그런데 원문 토큰의 `language` 로 쪽을 가름 | **문서 모호** — 번역 켤 때 원문 토큰에 `language` 가 늘 오는지 문서에 명시 없음. 운영은 동작 중 → 실물 확인 |
| `context` | 아래 ② · B | 없음(1차 사전 끔) | 빠짐(의도) | general 3 · text · terms · translation_terms | B 절 — 다름 3곳 |
| `enable_agent_text_input` | v6 만. 에이전트가 말한 글을 같은 소켓으로 (`/stt/rt/agent-text-input`) | 안 씀 | 같음(TTS 없음) | 켬 · TTS 재생에 맞춰 보냄 | 같음 |
| `client_reference_id` | usage logs 꼬리표 · 256자 (`/guides/usage-logs`) | run_tag | 같음 | 안 씀 | 빠짐(비용 나눠 보기용 · 선택) |
| `idle_timeout_ms` | 3000~20000 · 기본 20000 · keepalive/ping 이 다시 셈 (`/api-reference/stt/websocket-api`) | 안 보냄 | 같음(짧은 회) | 안 보냄 · keepalive 10초마다 | 같음 |
| zh-Hant · yue | 지원 목록에 코드 없음(`zh` 하나) (`/stt/concepts/supported-languages` · `/translation/supported-languages`). 번체 · 광둥어 출력 언급 없음. TTS `zh` 는 **간체만** (`/tts/concepts/supported-languages`) | zh 로 보내고 s2tw(+激光→雷射) | 문서에 없음(우회 · 결과에 표시) | 같은 방식 · context 는 t2s · TTS 간체 | 문서에 없음(우회) · TTS 간체는 문서와 같음 |

**다른 곳 수**: 실행기 0 · 운영 3(context 칸 사용법 — B 절 ⓐ ⓑ ⓒ). 문서 모호 2(운영 `language` 칸 · finalize 무음 조건), 문서에 없음 1(zh-Hant · yue).

## ② 튜닝 손잡이 표

| 손잡이 | 영향 | 형식 | 한도 · 권장 | 비용 | 출처 |
|---|---|---|---|---|---|
| `context.general` | 인식 · 번역(무엇에 관한 대화인지) | `[{key, value}]` | **2~8쌍** · 키는 몇 낱말 · 값은 이름이나 짧은 라벨(문장 아님) | 입력 텍스트 토큰 | `/stt/concepts/context#general` |
| `context.text` | 인식 · 번역(배경 · 데이터 시트) | 문자열(마크다운 제목 · 목록 OK) | 길어도 됨(전체 한도 안). 오디오에 나올 이름 · 낱말을 담을수록 효과 | 입력 텍스트 토큰 | `/stt/concepts/context#text` |
| `context.terms` | **인식**(철자 · 이름). 「이름과 특수어를 고치는 가장 직접적인 방법」 | `[문자열]` | 몇 낱말씩 · 순서 무관 · 긴 목록 OK · 대소문자 그대로 씀 · 흔한 말 · 숫자 · 문장 빼기 · **사람이 말하는 언어 · 문자로** | 입력 텍스트 토큰 | `/stt/concepts/context#terms` · `#other-languages` |
| `context.translation_terms` | **번역만**(「인식에는 terms 를 쓰라」) | `[{source, target}]` | 이름 그대로 두려면 자기 자신으로 매핑. one_way · two_way 둘 다 | 입력 텍스트 토큰 | `/stt/concepts/context#translation-terms` · `/translation/stt-translation#context-and-translation-terms` |
| context 전체 | 세션 시작 때 한 번 · 세션 내내 | — | **8,000 토큰(약 1만 자)** · 넘으면 `invalid_request` | 크면 연결 시작이 늦어짐(FAQ) | `/stt/concepts/context#context-size-limit` · `/faq` |
| `language_hints` · `_strict` | 인식(언어 · 문자 오인 방지) | `[ISO]` · bool | strict 는 한 언어 권장 | 없음 | `/stt/concepts/language-restrictions` |
| `enable_agent_text_input` + `agent_text` | 인식(사용자 답이 무엇에 대한 답인지 · 에이전트 목소리 걸러냄) | bool · 텍스트 프레임 | v6 만 · 재생에 맞춰 잘게 | 입력 텍스트 토큰(context 와 같은 단가) | `/stt/rt/agent-text-input#pricing` |
| 끝점 3종 | 지연 ↔ 정확도 · 문장 쪼개짐 | 숫자 | 위 표 | 없음 | `/stt/rt/endpoint-detection` |
| `finalize` | 지연(즉시 확정) ↔ 정확도 | 제어 메시지 | 200 ms 무음 뒤 · 몇 초 간격 이상 | 스트림 전체 길이로 과금 | `/stt/rt/manual-finalization` |
| 모델 | 정확도 | `stt-rt-v6` | 다른 실시간 모델 없음(v5 폐기 예정) | — | `/stt/models` |
| 커스텀 어휘 · 사용자 모델 · 세션 중 context 갱신 | — | — | **문서에 없음** — context 는 「시작 때 한 번 보내 세션 내내 쓴다」. 바꾸려면 새 세션 | — | `/stt/concepts/context#how-context-works` |

---

## A. 대조 — 덧붙임

### A-1 모델
- 실시간 STT 모델은 `stt-rt-v6`(Active) 뿐. `stt-rt-v5` Deprecated(2026-12-15 제거). 별칭은 `stt-rt-v4 → stt-rt-v5` 만 있다. (`/stt/models`)
- v6 변경점 중 우리와 닿는 것: context 를 더 잘 씀 · 숫자 · 단위 · 이름 · 전문어 인식 개선 · **실시간 번역이 번역 전에 모으는 말의 양을 스스로 조절**(첫 반응 지연과 연결될 수 있음) · 가격은 말하는 대로 적음(「15 dollars」를 `$15` 로 바꾸지 않음 — 수치 판정에 영향 가능). (`/stt/models` Nov 3 2026)
- 모델별 지원 기능은 `GET /v1/models` 로 확인할 수 있다(`supports_language_hints_strict` · `supports_endpoint_sensitivity` · `translation_targets` · `two_way_translation_pairs` 등). 문서 예시는 v4 · v3 것뿐이라 v6 값은 문서에 없음. (`/api-reference/stt/get_models`)

### A-2 언어 7개
| 언어 | 인식 | 번역 | 근거 |
|---|---|---|---|
| ko · ja · en · th | ✓ | ✓ | 지원 목록 · 「번역은 지원 언어의 모든 쌍」 (`/stt/concepts/supported-languages` · `/translation/supported-languages`) |
| zh | ✓ | ✓ | 같은 곳. 간체/번체 구분 문서에 없음 |
| zh-Hant | 코드 없음 | 코드 없음 | 문서에 없음. TTS 쪽만 「zh 는 간체만」 명시 (`/tts/concepts/supported-languages`) |
| yue | 코드 없음 | 코드 없음 | 문서에 없음. 광둥어 발화를 zh 로 받는 동작도 문서에 없음 |

- **우리 방식(zh 로 보내고 OpenCC s2tw)** 은 문서가 금하지도 권하지도 않는다 — 번체 · 광둥어 출력을 직접 지원한다는 문서가 없으니 우회가 유일한 길. 운영 `chinese.py` 의 실물 기록(2026-10-13: 광둥어 발화도 간체로 전사 · 번역)이 근거.
- 실행기가 yue 원문에 `language_hints=["zh"]` + strict 를 주는 것: strict 는 「알려진 한 언어」용이라 문서 취지에는 맞지만, 광둥어를 zh 로 묶어 strict 하면 어떻게 받는지는 문서에 없음 → 실물.

### A-3 한도 · 기타
- 분당 요청 100 · 동시 스트림 10 · 스트림 300분 · 메시지당 오디오 2,097,144 바이트. (`/stt/rt/limits-and-quotas` · `/api-reference/stt/websocket-api`)

## B. 튜닝 손잡이 — context

### B-1 칸별 정리 (문서)
- **general**: 도메인 · 주제를 꼭 넣어라(이름만으로는 무슨 대화인지 모름). 업체명 · 에이전트 이름 · 장소 · 사람. 2~8쌍. 키 이름은 자유, 일관되게.
- **text**: 대화 설명 · FAQ · 에이전트 지시 일부 · 데이터 시트(제목 아래 목록). 오디오에 나올 이름 · 낱말이 많을수록 도움.
- **terms**: 사람 · 장소 이름, 자사 브랜드 · 제품 · 서비스 이름, 분야 전문어 · 약어, 다른 철자. 흔한 말 · 누구나 아는 이름 · 문장 · 숫자 · 코드 · 날짜 · 가격은 빼라. 한 가지 꼴이면 활용형도 도움. 모델은 **문맥에 맞을 때만** 용어를 쓴다. 낯선 이름은 처음 틀리면 세션 내내 그 철자를 유지할 수 있어 terms 가 특히 효과.
- **translation_terms**: 번역 전용. 이름을 그대로 두려면 자기 자신으로 매핑.
- **칸 사이 중복 불필요**: text 에 이미 있는 말은 terms 에 다시 안 넣어도 됨.
- **다른 언어**: 「사람들이 말하는 언어로 context 를 써라. 키는 영어여도 되지만 **데이터는 번역하지 말라**」. 여러 언어를 섞어 말하면 terms 도 여러 언어로, **각 용어를 사람들이 말할 언어 · 문자로**. 한국어처럼 고유 문자 언어는 현지 이름을 그 문자로, 브랜드는 평소 표기대로.
- 출처: `/stt/concepts/context`(전 절)

### B-2 운영 통키가 넣는 것 (origin/main 56e43a0 · 코드 기준 · 값은 적지 않음)
| 칸 | 넣는 것 | 개수 · 형식 |
|---|---|---|
| general | 고정 3쌍(domain · topic · setting) · 영어 | 3쌍 · 값 하나는 한 문장 길이 |
| text | 역할 · 방향 · 시술 성격 4문장 · 영어 · 7개 언어 공통 | 424자 · 줄이지 않는 칸 |
| terms | 고유명사(`proper`) term 의 **ko 대표명만** | 74개(시드 .11, 언어마다 74 entry) |
| translation_terms | 정방향(ko → 현지명) + 역방향(현지명 → ko · 같은 현지명은 처음 것만) | 정방향 74 + 역방향 ≤74(zh 73 등) |
| 표기 | zh-Hant · yue 는 시드 번체를 t2s 로 간체 | — |
| 크기 | JSON 글자 수 약 **6,900~7,800자**(언어별 · 이번에 시드로 셈, zh-Hant · yue 는 t2s 없이 셈 — 근사) | 줄이기 기준 `CONTEXT_MAX_CHARS` 는 언어별 21,962~24,892자 |
| 거절 시 | `invalid_request` 면 general + text + 정방향만으로 1회 재연결 | — |

### B-3 운영이 문서와 다른 곳 (판정 「다름」 3곳)
- **ⓐ terms 에 현지어 이름이 없다.** terms 는 ko 대표명만. 손님이 말하는 현지어 시술명(예: 중국어 · 태국어 상표명)은 **인식 쪽 힌트가 없다** — 현지명은 translation_terms 의 source 로만 들어가는데, 문서는 translation_terms 를 「번역 전용, 인식에는 terms」라고 한다. 문서 권장(「각 용어를 사람들이 말할 언어 · 문자로」)대로면 현지명도 terms 에 들어가야 한다. → 외 → 한 방향 시술명 인식의 손잡이 후보.
- **ⓑ general · text 가 7개 언어 공통 영어.** 문서는 「사람들이 말하는 언어로 써라(키만 영어 가능)」. 다만 운영 text 는 데이터(이름)가 아니라 역할 지시문이라 「데이터를 번역하지 말라」에는 걸리지 않는다. 언어를 바꿨을 때 효과는 문서에 없음 → 실물 비교 후보.
- **ⓒ 크기 한도 해석.** 문서 한도는 **8,000 토큰(약 1만 자)**. 운영 `CONTEXT_MAX_CHARS` 는 21,962~24,892자(v6 · 시드 .7 로 「통과한 최대치」 실측 × 0.96). 실측으로 문서 근사치(1만 자)보다 2배 넘게 통과했다 = 글자 수가 아니라 토큰으로 재는 것으로 보이며, 실제 한도와 언어별 글자/토큰 비는 문서에 없음. 지금 운영 context(약 7~8천 자)는 두 기준 모두 안쪽이지만, 줄이기 기준은 문서 한도와 다른 근거로 잡혀 있다.
- (다름 아님 · 참고) general 의 `setting` 값이 한 문장 — 문서 권장 「값은 짧은 라벨」과 결이 다름. 3쌍은 권장 범위(2~8) 안.

### B-4 그 밖의 정확도 손잡이
- 문서에 있는 것: context 네 칸 · language_hints(+strict) · agent text input(v6) · 끝점 3종 · finalize 시점 · 모델 선택(v6 뿐). (② 표)
- **문서에 없음**: 커스텀 어휘 학습 · 사용자 적응 모델 · 세션 중 context 바꾸기 · 번역 문체(존댓말 등) 전용 설정 · 번체/광둥어 출력 설정. 번역 문체는 context(text) 로만 기울일 수 있다.

### B-5 비용
- **context 과금**: context 는 입력 텍스트 토큰으로 과금(agent text 문서: 「context 같은 다른 입력 텍스트 토큰과 같은 단가 · 모델에 닿은 텍스트만」 — `/stt/rt/agent-text-input#pricing`). context 는 **세션 시작 때 한 번** 보내고 세션 내내 쓰므로(`/stt/concepts/context#how-context-works`) 과금 단위는 **세션(=연결)당 한 번**으로 읽힌다 — 평가처럼 문장마다 새 세션이면 문장마다 붙는다. 「세션당 한 번만 센다」를 명시한 문장은 문서에 없음 → usage logs `input_text_tokens` 로 확인.
- **단가**(soniox.md §5 · soniox.com/pricing · 이번 재확인 안 함): 실시간 $0.12/시간 · 오디오 입력 $2.00/1M · 입력 텍스트(context) $4.00/1M · 출력 텍스트(번역 포함) $4.00/1M.
- **usage logs 칸**(`/api-reference/other/get_usage_logs`): 요청마다 `input_text_tokens` · `input_audio_tokens` · `input_audio_duration_ms` · `output_text_tokens` · `cost_usd` 와 그 쪼갬(`input_text_cost_usd` · `input_audio_cost_usd` · `output_text_cost_usd` …). 실패한 요청은 기록 안 됨(`/guides/usage-logs`).
- **1차 「실제 ≈ 추정 2배」 의 문서 근거**
  - 실행기 추정 = 보낸 오디오(말 + 끝 무음 2초) × $0.12/시간만. 출력 텍스트 토큰(원문 전사 + 번역)을 넣지 않았다(config `price_note`).
  - 문서상 비용은 입력/출력 × 텍스트/오디오로 쪼개 매긴다(usage logs 칸) → 출력 텍스트 토큰이 별도로 붙는다.
  - 수동 확정 문서: 「처리된 오디오가 아니라 **스트림 전체 길이**로 과금」(`/stt/rt/manual-finalization`) → 빈 프레임 뒤 `finished` 까지의 시간 등 보낸 오디오보다 긴 길이가 잡힐 수 있다.
  - 1차 실측(이 레포 `results/full-1/usage.json` · 쌍당 174회): 추정 약 $0.040 · 실제 $0.078~0.087 → 회당 약 $0.00023 대 $0.00047. 어느 쪽이 차이를 만드는지는 usage logs 의 쪼갠 칸을 봐야 가른다(요청 단위 칸이 있으므로 가를 수 있음).
- **context 켠 회당 비용 추정**: 운영 context 약 7~8천 자. 토큰 수는 문서 비(1만 자 ≈ 8천 토큰)로 치면 약 5.5~6.5천 토큰 → × $4/1M ≈ **회당 $0.022~0.026**(한·중·일·태 글자의 토큰 비는 문서에 없어 ± 큼). 1차 실제 회당 $0.00047 의 약 50배 — 평가에서 문장마다 세션을 열면 비용 대부분이 context 다. 실측 필요.

### B-6 지연에 닿는 설정
- 끝점: `endpoint_latency_adjustment_level`(0~3 · 올리면 빨라지고 더 쪼개지며 정확도 소폭↓) · `endpoint_sensitivity`(+ 면 끝점 잦음) · `max_endpoint_delay_ms`(말 끝 뒤 끝점 상한). 문서 저지연 시작값: 2 / 0.3 / 1500. 지금 우리 값(0 / -0.3 / 2000)은 **덜 끊는 쪽** — 문장 중간 잘림을 막으려 고른 값(운영 D-67)이라 완료 지연은 늘어난다. 음수 sensitivity 와 level > 0 을 같이 쓰지 말 것. (`/stt/rt/endpoint-detection`)
- 부분 결과: non-final 토큰은 말하는 중 계속 오고 응답마다 바뀐다 · 번역 토큰도 문장 끝을 기다리지 않고 조각마다 온다 (`/translation/stt-translation/rt-translation`). 번역 토큰엔 시각이 없다 (`/translation/stt-translation#timestamps`). 부분 결과를 켜고 끄는 설정은 문서에 없음(늘 옴).
- context 크기: 큰 context 는 세션이 준비되기까지를 늦춘다 → 연결 전 오디오를 버퍼링했다가 설정 직후 몰아 보내라 (`/faq`). **2차에서 context 를 켜면 첫 반응 지연이 늘 수 있다** — 조건별로 연결~첫 결과를 따로 재야 한다.
- v6: 실시간 번역이 번역 전 모으는 말의 양을 스스로 조절(`/stt/models`) — 1차 첫 반응 중앙 4.1초의 한 원인일 수 있으나 문서에 수치 없음.

## C. 2차 조건 후보

공통: 실행기 `config_message` 에 `context` 키만 더한다. 문장마다 새 세션이라 context 비용이 회마다 붙는다(B-5). 비용 추정은 B-5 비(1만 자 ≈ 8천 토큰)와 $4/1M 기준 · 근사.

| 조건 | 바뀌는 칸 | context 크기(근사) | 회당 추가 비용(근사) | 실물로 확인할 것 |
|---|---|---|---|---|
| 끔(1차) | 없음 | 0 | 0 | 기준선 |
| 프롬프트만 | `general` 3쌍 + `text`(424자) | 약 0.7천 자 | 약 $0.002 | 뜻 맞음 · 존댓말 변화 · 첫 반응 지연 변화 |
| 인식 사전만 | `terms` | 운영 방식(ko 74개)이면 약 0.6천 자 / 현지명 74개까지 넣으면 약 1.3~1.6천 자 | 약 $0.002 / $0.004~0.005 | 한 → 외: 원문 ko 시술명 인식 / 외 → 한: **현지명을 terms 에 넣어야** 효과가 있는지(B-3 ⓐ) |
| 번역 사전만 | `translation_terms` 정 + 역 | 약 6~6.4천 자 | 약 $0.019~0.021 | 시술명 정확도(1차 24%)가 얼마나 오르나 · 인식 틀린 말은 번역 사전으로 못 고치는지 |
| 전부(운영과 같음) | 네 칸 | 약 7~8천 자 | 약 $0.022~0.026 | 운영 재현 · 비용 실측(`input_text_tokens`) · 첫 반응 지연 |

- 「인식 사전만」은 두 갈래(ko 만 / ko + 현지명)로 나누면 B-3 ⓐ 를 바로 가를 수 있다.
- 실행기는 one_way 라 정방향 · 역방향 중 **그 회 방향 짝만** 넣는 변형도 가능(문서상 one_way 에도 translation_terms 사용 가능). 운영과 같게 할지(양방향 다 넣기)는 정할 것.
- 「전부」 조건은 운영과 달리 `two_way` 가 아니고 agent text 도 없다 — 운영 재현이 아니라 「운영 context 를 붙인 one_way」임을 결과에 적는다.

---

## 고쳐야 할 것 후보 (고치지 않음 · 목록만)

**실행기**
1. 예상 비용에 출력 텍스트 토큰 · context 토큰이 빠짐 → 2차에서 context 를 켜면 추정이 크게 어긋난다. usage logs 의 요청 단위 칸(`client_reference_id` 로 이미 꼬리표 있음)으로 회당 쪼갠 실비를 기록하는 쪽이 낫다.
2. 2차 context 조건을 넣을 칸이 없음(`config_message` 가 늘 context 없음).
3. context 켤 때 연결 직후 설정 전송과 첫 오디오 사이 대기가 지연 측정에 섞이는지 확인 필요(FAQ: 큰 context 는 준비를 늦춘다).

**운영**
1. terms 에 현지어 시술명이 없음(B-3 ⓐ) — 외 → 한 인식 힌트 부재.
2. general · text 를 말하는 언어로 쓰라는 문서 권장과 다름(B-3 ⓑ) — 효과는 실물로.
3. 줄이기 기준 `CONTEXT_MAX_CHARS`(약 2.2~2.5만 자)가 문서 한도(8,000 토큰 ≈ 1만 자)와 다른 근거(B-3 ⓒ) — 지금 크기는 안쪽이라 당장 문제 없음.
4. `enable_language_identification` 을 안 켜고 `language` 칸에 기댐 — 문서상 보장 문장 없음.
5. `client_reference_id` 미사용 — 세션 · 병원별 실비를 나눠 보려면 필요.
6. `api_key` 는 이미 헤더라 2027-01-15 폐기와 무관(확인만).

## 실물로 확인해야 할 것
1. context 토큰이 세션당 한 번 과금되는지 · 언어별 글자/토큰 비(usage logs `input_text_tokens`).
2. 1차 「실제 ≈ 추정 2배」 의 쪼갬 — `input_audio_cost_usd` · `output_text_cost_usd` · 스트림 길이 중 무엇인지.
3. 실제 context 한도(토큰) — 운영 실측 2.5만 자 통과와 문서 8천 토큰의 관계.
4. 현지명을 terms 에 넣었을 때 외 → 한 시술명 인식 변화.
5. general · text 를 말하는 언어로 바꿨을 때 변화.
6. context 를 켰을 때 연결 ~ 첫 결과 지연 증가량.
7. yue 원문에 `language_hints=["zh"]` + strict 가 광둥어 인식에 미치는 영향.
8. 운영: two_way 에서 `enable_language_identification` 없이 원문 토큰에 `language` 가 늘 오는지.
9. 운영: `finalize` 앞에 약 200 ms 무음이 확보되는지.
10. `GET /v1/models` 의 v6 지원 칸(`translation_targets` · `two_way_translation_pairs` 등)에 zh-Hant · yue 가 있는지.
