# DeepL — 2차 튜닝 손잡이 조사

조사 2026-12-10 · DeepL 문서 MCP(`https://developers.deepl.com/mcp`)의 문서 파일 시스템(`ls -R /` 전수) · 실제 API 호출 없음.
출처는 문서 경로(`https://developers.deepl.com` 뒤에 붙임). 문서에 없는 것은 「문서에 없음」. 기본 정리는 [deepl.md](deepl.md).

우리 방향 12개 = ko→{zh · zh-Hant · yue · ja · en · th} · {zh · zh-Hant · yue · ja · en · th}→ko (`eval/plan.md`).

## 0. 튜닝 손잡이 표

| 손잡이 | Voice 단독 | 두 단계(Voice 전사 → `/v2/translate`) | 언어 제한(우리 7개) | 비용 | Aure v2 와 같이 | 출처 |
|---|---|---|---|---|---|---|
| 모델 선택 | ✗ 칸 없음. 자동 — 대상 음성 + 조건 충족 시 음성 대상만 Aure v2 | ✓ `model_type` = `latency_optimized`(기본) · `quality_optimized` | Voice Aure v2: ko · ja · en 만. `model_type`: 「모든 언어쌍 호환」 | 문서에 없음 | — | /docs/voice/voice-api-requirements · /docs/translate/understanding-model-types |
| spoken terms(인식 사전, beta) | ✓ `spoken_terms_id` | ✓ (1단계 Voice 세션에 그대로) | 「모든 Voice 언어」 · 언어별 `spoken_terms` 기능 키로 확인. 목록 하나 **300자** | 문서에 없음(플랜이 모음 개수만 제한) | **✗** — 세션에 있으면 Aure v2 안 됨 | /docs/customize/improving-transcription-with-spoken-terms · /docs/customize/spoken-terms-requirements |
| glossary(번역 사전) | ✓ `glossary_ids` ≤ 10(우선순위) | ✓ `glossary_ids` ≤ 5(우선순위 아님) | 원문·대상 **둘 다** 지원해야. **th · yue 없음** → ko↔th · ko↔yue 불가 | 문서에 없음(플랜이 개수만 제한) | **✗** — 음성 대상에 걸리면 Aure v2 안 됨 | /docs/voice/voice-api-requirements · /api-reference/translate/request-translation · /api-reference/multilingual-glossaries/create-a-glossary |
| formality | ✓ default · formal/more · informal/less | ✓ + `prefer_more` · `prefer_less` | 대상 언어 `formality` 키로만 확인. 언어별 목록 문서에 없음(ja 추가 기록만) | 없음(칸 값) | 조건에 없음 | /api-reference/voice/request-session · /docs/languages/using-the-languages-api |
| custom_instructions | ✗ | ✓ ≤ 10 × 300자 | 대상 언어 `style_rules` 키. 표상 ko · ja · zh · zh-Hans · zh-Hant · en · th ✓ / **yue ✗** | 문서에 없음 | 해당 없음(Aure v2 는 Voice 음성) | /docs/customize/custom-instructions · /docs/getting-started/supported-languages |
| context | ✗ | ✓ 크기 한도 없음(요청 128 KiB 안) | 문서에 언어 제한 없음 | **과금 안 됨** | 해당 없음 | /docs/learning-how-tos/examples-and-guides/how-to-use-context-parameter |
| style rules(`style_id`) | ✗ | ✓ 대상 언어별 목록 1개 · 지시 최대 200 | `style_rules` 키(위와 같음) · **Pro API 만** | 문서에 없음 | 해당 없음 | /docs/customize/using-style-rules |
| style profile | ✗ | ✓ `style_profile_id`(glossary + style rules + TM 묶음) | 묶인 부품 따라감 | 플랜이 개수 제한 | 해당 없음 | /docs/customize/using-style-profiles |
| translation memory | ✗ | ✓ ≤ 5 · 임계 50~100(기본 75) | `translationMemory` 키: ko · ja · zh · zh-Hans · zh-Hant · en · th ✓ / yue ✗ | 문서에 없음 | 해당 없음 | /docs/customize/using-translation-memories · /docs/getting-started/supported-languages |
| example documents | ✗ | ✓ ≤ 10 · 대상 언어로 쓴 글 | `exampleDocuments` 키: 우리 중 **en 만** | 문서에 없음 | 해당 없음 | /docs/customize/using-example-documents |
| 원문 언어 고정 | ✓ `source_language_mode: fixed` | ✓ `source_lang` | th 는 외부 파트너라 원문 지정 필수 | — | **필수** | /api-reference/voice/request-session · /docs/voice/supported-voice-languages |
| 대상 음성 · speaker match | ✓ `target_media_languages`(≤1) · `target_media_voice: match` | — | match 는 DeepL 자체 음성 언어만(th 는 외부 파트너 → 프리셋 목소리로 떨어짐) | **STS 분**으로 따로 셈(단가 문서에 없음) | **필수** | /docs/voice/understanding-voice-sessions · /docs/best-practices/cost-control |

## 1. 모델

- **Voice 의 텍스트 번역 모델 — 문서에 없음.** Voice 요청 칸에 모델 선택이 없다(`model_type` 은 `/v2/translate` 에만). 「Translation is always provided by DeepL」 만 있다. 출처 /api-reference/voice/request-session · /docs/voice/supported-voice-languages
- **Aure v2** = DeepL 의 음성→음성 번역 모델. 「standard translated speech 보다 더 정확하고, 화자와 번역 음성 사이 지연이 짧다 — 특히 일본어 · 한국어 대상」. 2026-12-04 출시. 출처 /docs/voice/understanding-voice-sessions#translated-speech-with-aure-v2 · /docs/resources/roadmap-and-release-notes(December 4)
- **조건**(전부 충족해야, 아니면 오류 없이 standard 음성으로): 원문 · 대상 각각 en · fr · de · ja · ko · es(fr-CA · es-419 대상 제외) · `source_language_mode: fixed` · 음성 대상에 `target_media_voice: match` · **그 음성 대상에** glossary 없음 · **세션에** spoken terms 없음. 「언어 · 원문 고정 · glossary · spoken terms 제한은 임시」. 출처 /docs/voice/voice-api-requirements#aure-v2-requirements
  - 발주서의 「용어집 없음」을 바로잡음: 문서 표현은 「None for the translated speech target」 — 세션 전체가 아니라 **음성 대상 언어에 걸린 glossary** 기준이다(대상 1개로 돌리면 결과는 같다).
- **Aure v2 가 켜지면 대상 텍스트(`target_transcript_update`)도 Aure v2 결과인가 — 문서에 없음.** 문서는 「a session's **translated speech target** only」에 Aure v2 를 쓴다고만 한다. 출처 /docs/voice/voice-api-requirements
- **우리 쌍 중 Aure v2 조건을 언어로 만족하는 것**: ko→ja · ko→en · ja→ko · en→ko (4개). zh · zh-Hant · th · yue 가 끼는 8개는 불가.
- Aure v2 자체 상태: `translated_speech` 기능은 `/v3/languages` 에서 모든 Voice 언어에 beta 표시가 남아 있음(10-01 릴리스 노트). 출처 /docs/resources/roadmap-and-release-notes

## 2. spoken terms (인식 사전, beta)

| 항목 | 내용 | 출처 |
|---|---|---|
| 만드는 API | `POST /v3/spoken-terms` {name, term_lists:[{lang, entries}]} → `spoken_terms_id` · 추가 `PATCH /v3/spoken-terms/{id}`(병합) · 교체 `PUT …/term-lists` · 목록 · 조회 · 삭제 | /api-reference/spoken-terms/* |
| 형식 | 언어 하나 = 목록 하나. `entries` = 줄바꿈으로 나눈 낱말. **단일 언어**(번역 아님). 대소문자 구분 · 중복 · 빈 줄 · 제어문자 · 앞뒤 공백 금지 | /docs/customize/spoken-terms-requirements |
| 한도 | **목록 하나에 총 300자** · 모음 이름 1024 바이트 · 계정당 모음 수는 플랜 | 같은 곳 |
| 언어 | 「모든 DeepL Voice 언어」. 언어 코드 ISO 639-1(`zh` 하나 — 간체·번체 구분 문서에 없음). 확인 = `GET /v3/languages?resource=voice` 의 원문 `spoken_terms` 키. 외부 파트너 언어(th 포함)도 06-05 부터 지원(beta) | /docs/customize/improving-transcription-with-spoken-terms · /docs/resources/roadmap-and-release-notes(June 5) |
| 비용 | 문서에 없음. 「Voice API 가 들어 있는 모든 플랜」 | 같은 곳 |
| Aure v2 와 충돌 | **있음** — 세션에 spoken terms 가 있으면 Aure v2 안 됨 | /docs/voice/voice-api-requirements |
| 반영 | 세션 시작 때 고정. 수정은 **이후 시작한 세션부터**(진행 중 세션 영향 없음) | /docs/customize/improving-transcription-with-spoken-terms |
| beta | 운영용 아님 · 예고 없이 바뀌거나 없어질 수 있음 | /docs/resources/alpha-and-beta-features |

**우리 사전 크기 대비(참고 계산, 문서 아님)**: `eval/check/names-by-lang.json` 의 한국어 시술명 고유 240개를 줄바꿈으로 이으면 1,488자 → 300자 한도의 약 5배. 언어별 정답 표기도 1,776~2,817자. **시술명 전체를 넣을 수 없고, 고를 기준이 필요하다.**

## 3. glossary (번역 사전)

| 항목 | 내용 | 출처 |
|---|---|---|
| v2 / v3 | v2 = 한 쌍 · 수정 불가(지우고 다시). v3 = 다국어(사전 여러 개) · 수정 가능 · 권장. 어느 쪽으로 만든 것이든 번역 엔드포인트에서 동작. 두 버전 섞어 쓰지 말 것 | /docs/customize/glossary-v2-vs-v3-endpoints |
| 다국어 | glossary 하나에 dictionary(한 방향 한 쌍) 여러 개. 양방향은 역방향 사전을 따로 넣음 | /docs/customize/managing-glossaries |
| 세션당 | Voice `glossary_ids` 최대 10 · 앞쪽 우선 · 모르는 ID 무시 · 넘으면 400. `/v2/translate` 는 최대 5 · 목록 전부가 그 쌍 사전을 가져야(아니면 400) | /docs/voice/voice-api-requirements · /api-reference/voice/request-session · /api-reference/translate/request-translation |
| 항목 한도 | 사전 하나 10 MB · 항목 원문/대상 각 1024 바이트 · 중복 원문 금지 · 계정당 개수는 플랜 | /docs/customize/managing-glossaries |
| 형식 | TSV(기본) · CSV | 같은 곳 |
| Thai | glossary 언어 목록(`source_lang` · `target_lang` enum)에 **th 없음** · 언어 표 `glossaries: false`. 기능은 원문+대상 둘 다 지원해야 → **ko→th · th→ko 둘 다 불가** | /api-reference/multilingual-glossaries/create-a-glossary · /docs/languages/using-the-languages-api |
| yue | glossary 목록에 없음(Voice 도 미지원) | 같은 곳 |
| 띄어쓰기 없는 언어 | ja · zh · th 는 전사가 낱말 경계를 정함 → 사전 원문은 **전사가 실제로 내는 꼴**과 같아야. 여러 낱말 용어는 전사 조각이 갈리면 놓칠 수 있음(길수록 위험). 「스트리밍 전사의 본질, 일시적 제한 아님」 | /docs/voice/overview#glossaries-in-realtime-voice |
| 원문 감지 | 원문을 감지로 두면, 감지 언어 쌍 사전이 없는 glossary 는 안 걸림 | 같은 곳 |
| zh-Hant 대상 | **문서끼리 다름.** API 참조: 대상에 `zh`(모든 변종에 적용) 또는 `zh-Hant`(그 변종만) 가능, 한 glossary 안에서 둘 섞기 불가. 안내 문서: 「`zh` 로 만들고 `zh-Hant` 는 쓰지 말 것 — 변종 코드로 만들면 실패」 → 실물 확인 | /api-reference/multilingual-glossaries/create-a-glossary · /docs/customize/customizations-for-variants |
| zh-Hant 원문(대만→ko) | Voice 원문은 `zh` 뿐 → 사전 원문도 `zh`(원문은 항상 기본 언어) | 같은 곳 |
| 비용 | 문서에 없음 | — |

## 4. formality

- Voice 값: `default` · `formal`/`more` · `informal`/`less`. 출처 /api-reference/voice/request-session
- `/v2/translate` 값: 위 + `prefer_more` · `prefer_less`(지원 안 하는 언어면 기본으로). 지원 안 하는 대상에 `more`/`less` 를 주면 **요청 실패**. 출처 /api-reference/translate/request-translation
- Voice 에서 지원 안 하는 대상에 formality 를 주면 어떻게 되나 — **문서에 없음**.
- 대상 언어별 지원(ko · ja · zh · zh-Hant · en · th) — **문서에 정적 목록 없음.** `GET /v3/languages?resource=voice`(또는 `translate_text`)의 대상 `features.formality` 로만 확인하라고 한다(대상만 보면 됨). 릴리스 노트에 「ja formality 추가」 기록만 있음. 예시 응답에서 en-US 는 formality 없음. 출처 /docs/languages/using-the-languages-api · /docs/languages/migrating-from-v2-languages · /docs/resources/roadmap-and-release-notes

## 5. 세션 한도 · 요금

| 항목 | 내용 | 출처 |
|---|---|---|
| 동시 세션 수 | **문서에 없음**(같은 오디오로 동시 세션을 여러 개 열라는 안내만). 1차의 10 은 가정 그대로 | /docs/voice/voice-api-requirements |
| 세션 한도 | 대상 ≤ 5(음성 포함) · 음성 대상 ≤ 1 · glossary ≤ 10 · 조각 ≤ 100 KB/1초(권장 50~250 ms) · 최대 2배속 · 30초 무입력이면 종료 · 연결은 언제든 끊길 수 있음 → 재연결 | 같은 곳 |
| 분당 단가 | **문서에 없음** | — |
| 과금 단위 | **STT 분**(전사+텍스트 번역)과 **STS 분**(번역 음성)이 따로인 단위 — 비용 한도 · 키 한도 · 사용량이 각각. 대상 음성을 받으면 STS 분이 STT 분에 더해지는지 대신하는지는 문서에 없음 | /docs/best-practices/cost-control · /api-reference/usage-and-quota/check-usage-and-limits |
| 올림 | `/v2/usage` 의 `speech_to_text_minutes_count`(현재 기간 사용량): 「밀리초를 가까운 분으로 올림」 — 기간 합계 숫자에 대한 설명. 세션마다 올림인지는 문서에 없음(1차 실측은 합계 올림과 맞음) · 분석 API 는 소수 둘째 자리 | /api-reference/usage-and-quota/check-usage-and-limits · /api-reference/admin-api/get-language-pair-usage-analytics |
| Pro / Free | Voice 는 유료 API 구독 전부. 사용량 분 필드 · 비용 한도는 「API Pro」 기준. Growth 등 플랜 이름별 차이는 문서에 없음(가격 페이지로 넘김) | /docs/voice/overview · /docs/best-practices/cost-control |
| 두 단계 추가 비용 | `/v2/translate` 는 `text` 글자 수로 과금 · `context` 는 과금 안 됨 · 원문=대상이어도 과금. Voice 분과 따로 | /docs/resources/usage-limits · /docs/learning-how-tos/examples-and-guides/how-to-use-context-parameter |

## 6. 두 단계 경로 (Voice 전사 → `/v2/translate`)

- **Voice 를 대상 없이(전사만) 돌릴 수 있나 — 문서에 명시 없음.** `target_languages` 에 「required」 표시가 없고(원문 매체 형식만 required), 대상 없는 예시도 없다 → 실물 확인. 대상 1개를 넣고 원문 전사만 쓰는 우회는 문서상 가능. 출처 /api-reference/voice/request-session
- `/v2/translate` 손잡이:
  - `custom_instructions` ≤ 10 × 300자. **대상 언어 제한 = `style_rules` 기능 키**(언어 표: ko · ja · zh · zh-Hans · zh-Hant · en · th ✓, yue ✗). 지시문은 영어 또는 대상 언어로. 문장 · 단락 단위로 적용(전체 재구성용 아님). 모든 `model_type` 과 호환. 출처 /docs/customize/custom-instructions · /docs/languages/using-the-languages-api · /docs/getting-started/supported-languages
  - `context`: 번역 안 되고 과금 안 됨 · 크기 한도 없음(요청 128 KiB) · **지시문(LLM 프롬프트)용 아님** — 앞뒤 문장을 넣는 칸. 실시간이면 직전 확정 문장들을 넣는 용도. 출처 /docs/learning-how-tos/examples-and-guides/how-to-use-context-parameter
  - `glossary_ids` ≤ 5 · `style_id`(Pro) · `translation_memory_id` · `customizations` 객체(새 통합 권장) · `style_profile_id`(개별 칸과 같이 못 씀). 출처 /api-reference/translate/request-translation
  - `model_type`: `latency_optimized`(생략 시 기본) · `quality_optimized` · `prefer_quality_optimized`(구 값 = quality). 응답 `model_type_used`. 「2025-12 기준 모든 언어 next-gen 모델 지원」 · 쌍에 따라 두 값이 같을 수 있음. 출처 /docs/translate/understanding-model-types
- **지연** — 수치 문서에 없음. `latency_optimized` 가 「가능한 한 빠르게」라는 서술뿐. `show_translation_memory_matches` 는 응답 시간을 늘린다고 명시. 출처 같은 곳 · /api-reference/translate/request-translation
- **광둥어 경로(문서 근거 새로 찾음)**: 텍스트 번역 언어 표에 `YUE`(Cantonese) `translation: true` 가 있다(glossary · style rules · TM 은 false). 원문/대상 어느 쪽으로 쓸 수 있는지는 표에 없음 → `/v3/languages?resource=translate_text` 로 확인. Voice 원문 인식이 yue 를 못 하므로 **ko→yue 만** 두 단계로 가능성이 있다(yue→ko 는 여전히 불가). 출처 /docs/getting-started/supported-languages

## 7. 그 밖의 손잡이

| 손잡이 | Voice | 두 단계 | 메모 | 출처 |
|---|---|---|---|---|
| Style Rules | ✗ | ✓ `style_id` | 날짜·숫자 형식 규칙 + 저장된 custom instructions(목록당 ≤ 200). Pro API 만 | /docs/customize/using-style-rules |
| Style Profiles | ✗ | ✓ `style_profile_id` | glossary 여러 개 + 대상 언어별 style rules 1개 + 원문 언어별 TM ≤ 5 묶음. `custom_instructions` 와 같이 못 씀 | /docs/customize/using-style-profiles |
| Translation Memories | ✗ | ✓ | TMX 업로드로만 생성(빈 TM 만들기 없음) · API 로 내용 수정은 「개발 중」 · 비슷한 문장(기본 75%) 재사용 | /docs/customize/using-translation-memories · /api-reference/translation-memory/import-a-translation-memory · 릴리스 노트 |
| Example documents | ✗ | ✓ | 대상 언어로 쓴 글을 올려 문체·용어 맞춤 · 우리 중 en 대상만 · 계정에 기능이 켜져 있어야 | /docs/customize/using-example-documents |
| Voice 맞춤 전체 | spoken terms + glossary 둘 뿐 | — | 「Two optional features」 | /docs/voice/overview#customization |

## 8. 2차 평가에서 DeepL 로 돌릴 수 있는 조건 후보

| 조건 | 내용 | 덮는 방향(12개 중) | 비고 |
|---|---|---|---|
| A. 사전 끔 | 1차와 같음 | 10(yue 2 방향 제외) | 기준선 |
| B. spoken terms | 원문 언어 목록 300자 | 10 | beta · 시술명 선별 필요 |
| C. glossary | 쌍별 사전, Voice `glossary_ids` | 8 = ko↔zh · ko↔zh-Hant · ko↔ja · ko↔en | th 2 · yue 2 불가 |
| D. B + C | 둘 다 | 8 | 같은 세션에 함께 쓸 수 있다고 명시 |
| E. Aure v2 | 대상 음성(match) + fixed + 사전 없음 | 4 = ko→ja · ko→en · ja→ko · en→ko | 텍스트도 Aure v2 인지 미상 · STS 분 비용 · 사전과 같이 못 씀 |
| F. 두 단계(전사 → `/v2/translate`) | custom_instructions + context(+ glossary · `model_type`) | custom_instructions 기준 10 + ko→yue 후보 1 = 최대 11 | glossary 는 th · yue 제외. 지연이 두 번 쌓임 |
| F′. 두 단계 + spoken terms | 1단계에 B | F 와 같음 | |

방향별로 보면:

| 방향 | A | B | C·D | E | F |
|---|---|---|---|---|---|
| ko→zh · zh→ko | ✓ | ✓ | ✓ | ✗ | ✓ |
| ko→zh-Hant · zh-Hant→ko | ✓ | ✓ | ✓(대상 코드 확인 필요) | ✗ | ✓ |
| ko→ja · ja→ko | ✓ | ✓ | ✓ | ✓ | ✓ |
| ko→en · en→ko | ✓ | ✓ | ✓ | ✓ | ✓ |
| ko→th · th→ko | ✓ | ✓(beta, 외부 파트너) | ✗ | ✗ | ✓(glossary 빼고) |
| ko→yue | ✗ | ✗ | ✗ | ✗ | △ 텍스트 대상 YUE 확인 필요 |
| yue→ko | ✗ | ✗ | ✗ | ✗ | ✗ |

## 9. 실물로 확인해야 할 것

1. `GET /v3/languages?resource=voice&include=beta&include=external` — 7개 언어의 `spoken_terms` · `formality` · `glossary` · `translated_speech`(external 여부) 키.
2. `GET /v3/languages?resource=translate_text` — ko · ja · zh · zh-HANT · en · th 의 `formality` · `style_rules`, 그리고 `YUE` 가 대상으로 되는지.
3. Voice 세션을 `target_languages` 없이(또는 빈 배열로) 만들 수 있는지(400 여부).
4. Aure v2 세션(ko→ja 등)에서 `target_transcript_update` 텍스트가 표준 세션과 달라지는지 — 같은 오디오로 비교.
5. Aure v2 세션이 STS 분만 쓰는지, STT 분도 같이 쓰는지 — `/v2/usage` 전후 비교.
6. Voice 에서 formality 를 지원 안 하는 대상에 `formal` 을 넣으면 400 인지, 무시인지.
7. zh-Hant 대상 glossary — `target_lang: zh` 와 `zh-Hant` 각각으로 만들어지는지, Voice `zh-HANT` 대상에 걸리는지.
8. spoken terms `zh` 목록이 대만(번체) 원문 전사에 걸리는지 · 목록에 간체/번체 중 무엇을 써야 하는지.
9. 시술명 사전을 300자 안에서 고를 때 인식률이 실제로 오르는지(B 단독 대 A).
10. ja · zh 원문에서 glossary 원문 꼴이 전사 낱말 경계와 맞아 걸리는지 — 걸린 건수 세기.
11. 동시 세션 한도(1차 가정 10)와 429 가 나는 지점.
12. 두 단계 지연 — Voice 원문 확정 → `/v2/translate` 응답까지, `latency_optimized` 대 `quality_optimized`.
