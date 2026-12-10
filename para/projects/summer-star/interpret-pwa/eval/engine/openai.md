# OpenAI (GPT) — 실시간 음성 번역

조사 2026-12-09 · 출발 https://developers.openai.com/llms.txt · 문서에 없는 것은 「문서에 없음」.

## 1. 후보 · 연결
| 후보 | 하는 일 | 연결 | 출처 |
|---|---|---|---|
| **A. gpt-realtime-translate** | 말 → 번역 음성 + 번역 텍스트(델타). 사람 말 통역 전용 | WS `wss://api.openai.com/v1/realtime/translations?model=gpt-realtime-translate` · WebRTC 도 | https://developers.openai.com/api/docs/guides/realtime-translation |
| B. gpt-realtime-2.1 + 지시문 | 범용 음성 에이전트. 번역용 안내 없음 | WS `v1/realtime` | https://developers.openai.com/api/docs/models/gpt-realtime-2.1 |
| C. gpt-live-transcribe + 텍스트 번역 | 실시간 전사(텍스트) 뒤 별도 번역 호출 | WS `v1/realtime?intent=transcription` | https://developers.openai.com/api/docs/guides/realtime-transcription |
| (gpt-4o-transcribe) | Deprecated · 실시간 전사 미지원 | — | https://developers.openai.com/api/docs/models/gpt-4o-transcribe |

## 2. 언어 (A 기준)
| 언어 | 입력 | 출력 |
|---|---|---|
| ko · zh · ja · en · th | 문서에 없음 | 문서에 없음 |
| zh-Hant(번체 출력) | 문서에 없음 | 문서에 없음 |
| yue | 문서에 없음 | 문서에 없음 |

- **지원 언어 목록 자체가 문서에 없음.** 출력 언어는 `audio.output.language`(문자열)로만 정함 · 예시는 es · fr · en.
- 전사(C)의 `languages` 는 `yue` · `cmn` · `zh-tw` · `zh-hk` 같은 코드 형식을 받는다고 적혀 있음(전체 목록은 문서에 없음, th 문서에 없음).
- → 7개 언어 각각 실물 1회로 확인해야 함.

## 3. 사전
| 후보 | 사전 | 출처 |
|---|---|---|
| A | **넣을 곳 없음.** 세션에서 바꿀 수 있는 건 출력 언어 · 입력 전사 · 잡음 제거 셋뿐 | https://developers.openai.com/api/reference/resources/realtime/translation-client-events |
| C | 전사 `prompt`(상황 설명) · `keywords`(배열, 힌트) — 인식 쪽만. 번역 단계(텍스트 LLM)는 프롬프트에 용어집 가능 | https://developers.openai.com/api/docs/guides/realtime-transcription |

## 4. 오디오 · 지연 측정 (A)
| 항목 | 내용 |
|---|---|
| 형식 | WS: base64 **24 kHz PCM16 mono** 만 → mp3 변환 필요 · 200 ms 청크 권장 |
| 끝 | commit 없음. `session.close` → 남은 출력 → `session.closed`. 세션 중엔 무음을 계속 붙이라고 안내 |
| 이벤트 | `session.output_transcript.delta`(번역 텍스트, 덧붙이기만) · `session.output_audio.delta` · `session.input_transcript.delta`(원문 전사, 켰을 때) |
| 확정 | 번역 텍스트 done 이벤트 문서에 없음 → `session.closed` 를 끝으로 봄 |
| 시각 | 델타에 `elapsed_ms`(200 ms 단위) · 실제 시각 없음 → 클라이언트에서 잰다 |

## 5. 요금 · 회당 비용
| 모델 | 단가 | 출처 |
|---|---|---|
| gpt-realtime-translate | **$0.034 / 분**(오디오 길이) | https://developers.openai.com/api/docs/models/gpt-realtime-translate |
| gpt-live-transcribe · gpt-realtime-whisper | $0.017 / 분 | 각 모델 페이지 |
| gpt-realtime-2.1 | 오디오 입력 $32 / 출력 $64 per 1M 토큰 | 모델 페이지 |

- 「스트리밍 번역 · 전사는 오디오 길이로 과금」(https://developers.openai.com/api/docs/guides/realtime-costs). 보낸 오디오 기준인지 세션 시간 기준인지, 무음 과금, 회 단위 최소 과금은 **문서에 없음**.
- 회당 추정(A, 7초): **≈ $0.004**. C 는 전사 ≈ $0.002 + 텍스트 번역 호출 비용.

## 6. 한도
- 분당 오디오 분: translate Build 200 · Launch 650 · Grow 850. 동시 세션 수 · 세션 최대 길이 문서에 없음.
- 티어: Build = 누적 $5 결제 · Launch = $100. 모델 한도 표가 있어도 조직 접근 권한은 따로 확인.
- 출처 https://developers.openai.com/api/docs/guides/rate-limits

## 7. 평가에 붙이는 법 (정리)
- 기본 = A(gpt-realtime-translate). 사전 켬 조건은 A 로는 **불가** → 사전 축은 「끔만」 또는 C(전사 + 텍스트 번역에 용어집)로 따로 — 정할 것.
- 대만 번체 · 광둥어 · 태국어 지원은 실물 확인 1회씩 먼저.
