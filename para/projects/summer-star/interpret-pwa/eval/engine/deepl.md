# DeepL — Voice API

조사 2026-12-09 · 출발 https://developers.deepl.com/llms.txt · 문서에 없는 것은 「문서에 없음」.

## 1. 제품 · 연결
| 항목 | 내용 | 출처 |
|---|---|---|
| 하는 일 | 오디오 1개 → 원문 전사 + 대상 언어별 번역 텍스트(+ 선택 번역 음성) | https://developers.deepl.com/docs/voice/overview |
| 연결 | ① REST `POST /v3/voice/realtime` → `streaming_url` + 1회용 token ② WebSocket `wss://api.deepl.com/v3/voice/realtime/connect?token=…` | https://developers.deepl.com/api-reference/voice/request-session |
| 플랜 | 유료 DeepL API 구독이면 사용(Free 제외). 별도 신청 필요 여부 문서에 없음 | overview |
| 대상 수 | 세션당 대상 언어 최대 5 | https://developers.deepl.com/docs/voice/voice-api-requirements |

## 2. 언어
| 언어 | 원문(음성) | 대상(텍스트) | 비고 |
|---|---|---|---|
| ko | ✓ | ✓ | |
| zh | ✓ `zh` | ✓ `zh` · `zh-HANS` | |
| zh-Hant | 원문 코드는 `zh` 뿐 | ✓ `zh-HANT` | 대만 → 한국어는 `zh` 로 보냄 |
| **yue** | **문서에 없음** | **문서에 없음** | 목록 · enum 어디에도 없음 → 광둥어 방향 미지원으로 봄 |
| ja · en | ✓ | ✓ | |
| th | ⎋ 외부 파트너 · **자동 감지 안 됨 → source_language 필수** | ✓ | |

출처 https://developers.deepl.com/docs/voice/supported-voice-languages · 확인 API `GET /v3/languages?resource=voice`

## 3. 튜닝 (사전 · 프롬프트) — 12-10 다시 확인
Voice 세션(`POST /v3/voice/realtime`) 요청 칸 전체: source_media_content_type · message_format · source_language · source_language_mode ·
target_languages · target_media_languages · target_media_content_type · target_media_voice · **spoken_terms_id** · **glossary_id / glossary_ids** · **formality**

| 손잡이 | Voice | 내용 |
|---|---|---|
| `spoken_terms_id` | ✓ (beta) | Spoken Terms 모음 — **전사(인식)용 사전**. 시술명을 원문에서 제대로 받아쓰게 |
| `glossary_id` · `glossary_ids` | ✓ | **번역용 사전**. 우선순위 배열(세션당 최대 10) · 원문-대상 쌍 사전 필요 · 태국어는 glossary 언어 목록에 없어 ko→th · th→ko 둘 다 불가 · 전사 조각에 걸친 여러 단어 용어는 놓칠 수 있음 · ja/zh/th 는 경계가 전사에 달림 |
| `formality` | ✓ | default · formal · more · informal · less |
| `context` · `custom_instructions` · `style_id` · `model_type` | ✗ | **텍스트 번역(`/v2/translate`)에만** 있음. Voice 에는 없음 |

텍스트 API 쪽(참고): `custom_instructions` 최대 10개 × 300자 · `context`(번역 안 되고 과금 안 됨) · `style_id`(Style Rules, Pro) · `glossary_ids` 최대 5 · `model_type`.
→ DeepL 에 「프롬프트」를 넣으려면 Voice 단독으로는 불가, 「Voice 전사 → /v2/translate(custom_instructions + context + glossary)」 두 단계로만 가능.

출처 https://developers.deepl.com/docs/voice/overview · https://developers.deepl.com/api-reference/voice/request-session · https://developers.deepl.com/api-reference/translate/request-translation · https://developers.deepl.com/docs/customize/using-style-rules
(12-10 확인: 세션 glossary 최대 10 — voice-api-requirements#session-limits · spoken terms 는 `POST /v3/spoken-terms`, 언어당 300자. 손잡이 전체 · Aure v2 · 2차 조건 후보는 [deepl-tuning.md](deepl-tuning.md))

## 4. 오디오 · 지연 측정
| 항목 | 내용 |
|---|---|
| 형식 | **MP3(`audio/mpeg`) 바로** · PCM s16le 8/16/44.1/48 kHz · Opus · FLAC · AAC. mono 만 |
| 청크 | 최대 100 KB 또는 1초 · 권장 50~250 ms · 실시간 2배속까지 |
| 끝 | `end_of_source_media` → `end_of_source_transcript` → `end_of_target_transcript` → `end_of_stream` |
| 부분/확정 | `target_transcript_update` 의 `tentative` / `concluded` |
| 시각 | `start_time/end_time`(입력 기준 ms 추정) · 처리 지연 필드 없음 → 클라이언트에서 잰다 |
| 기타 | 30초 데이터 없으면 세션 끝 · token 1회용 |

출처 https://developers.deepl.com/api-reference/voice/voice.asyncapi.yaml

## 5. 요금 · 회당 비용
| 항목 | 내용 |
|---|---|
| 분당 단가 | **문서에 없음**(API 가격 페이지에 표 없음) · 제3자 약 $1.85/시간(확인 안 됨) |
| 과금 단위 | 「보낸 오디오 분 합계」 · 연결 시간 · 전송 속도 무관 |
| 올림 | `/v2/usage` 의 기간 사용량 분 수가 「밀리초를 가까운 분으로 올림」(check-usage-and-limits) — **세션마다 올림인지는 문서에 없음** · 1차 실측은 합계 올림 |
| 단위 | STT 분(전사 + 텍스트 번역)과 STS 분(번역 음성)이 따로인 단위(cost-control) |
| 번역 글자 과금 분리 | 문서에 없음 |
| 회당 추정 (7초) | 합계 올림이면 ≈ $0.004 · **세션마다 1분 올림이면 ≈ $0.03** (회당 비용이 7배 이상 갈림) |

출처 https://developers.deepl.com/api-reference/voice/deepl-voice-api-service-specification-updates · support 과금 문서는 403 으로 못 읽음

## 6. 한도
동시 세션 · 세션 최대 길이 · 분당 한도 수치 모두 문서에 없음. 429 면 지수 백오프.

## 7. 평가에 붙이는 법 (정리)
- 방향마다 새 세션 · 대상 1개 · mp3 그대로.
- **광둥어(yue) 두 방향은 미지원 칸.** 태국어는 원문 언어 지정, 태국어 사전 켬은 불가.
- 단가와 올림 규칙은 계정 사용량 화면 또는 영업 문의로 — 시범 몇 회 뒤 사용량으로 실측.
