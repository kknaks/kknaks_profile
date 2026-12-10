# Soniox — 실시간 음성 번역

조사 2026-12-09 · 출발 https://soniox.com/llms.txt → https://docs.soniox.com/llms.txt · 문서에 없는 것은 「문서에 없음」.

## 1. 제품 · 연결
| 항목 | 내용 | 출처 |
|---|---|---|
| 방식 | 실시간 STT 설정에 `translation` 블록을 붙인다. 번역 전용 모델 없음 | https://docs.soniox.com/translation/stt-translation/rt-translation |
| 모델 | `stt-rt-v6`(현행) · `stt-rt-v5` 는 2026-12-15 제거 → v6 로 자동 | https://docs.soniox.com/stt/models |
| 연결 | WebSocket `wss://stt-rt.soniox.com/transcribe-websocket` · `Authorization: Bearer` | https://docs.soniox.com/api-reference/stt/websocket-api |
| 출력 | 텍스트만. 원문 토큰과 번역 토큰이 한 스트림에 섞여 옴(`translation_status`). 음성은 별도 TTS | 같은 곳 |
| 방향 | `one_way`(target 하나, 원문 자동 감지) · `two_way`(언어 a ↔ b) | https://docs.soniox.com/translation/stt-translation |

## 2. 언어
| 언어 | 인식 | 번역 대상 | 비고 |
|---|---|---|---|
| ko | ✓ | ✓ | |
| zh | ✓ | ✓ | 변종 구분 없음 |
| zh-Hant | 문서에 없음 | 문서에 없음 | 번체 출력 문서에 없음. 통키 운영은 zh 로 받고 s2tw 변환 + 「激光 → 雷射」(langs.py · D-35 — s2twp 는 오변환이라 안 씀) |
| yue | 문서에 없음 | 문서에 없음 | 지원 언어 목록에 없음. 통키 운영은 yue 세션을 zh 로 보냄 — 실측 필요 |
| ja · en · th | ✓ | ✓ | |

출처 https://docs.soniox.com/translation/supported-languages · 「Translation works between any pair of supported languages」.

## 3. 사전
| 항목 | 내용 |
|---|---|
| 넣는 곳 | 시작 설정의 `context`: `general`(key/value) · `text` · `terms`(인식용) · `translation_terms`([{source,target}] 번역용) |
| 한도 | context 전체 8,000 토큰(약 1만 자). 넘으면 `invalid_request` |
| 비용 | context 입력 텍스트 토큰 $4.00 / 1M |
| 통키 | 운영이 이미 시드 .11 고유명사 74개 정방향 + 역방향으로 넣고 있음(코드 레포 #15) |

출처 https://docs.soniox.com/stt/concepts/context

## 4. 오디오 · 지연 측정
| 항목 | 내용 |
|---|---|
| 형식 | `audio_format: auto` 로 **mp3 바로** 가능 · raw PCM(`pcm_s16le` 등) |
| 끝 | 빈 텍스트 프레임 → 남은 결과 + `finished: true` |
| 확정 | 끝점 감지(`max_endpoint_delay_ms` 500~3000, 기본 2000) 또는 `{"type":"finalize"}` → `<fin>` |
| 부분/확정 | `is_final` false/true |
| 시각 | 원문 토큰만 `start_ms/end_ms`. **번역 토큰엔 시각 없음** → 지연은 클라이언트에서 마지막 소리 보낸 때 → 마지막 확정 번역 받은 때 |

출처 https://docs.soniox.com/stt/rt/real-time-transcription · https://docs.soniox.com/stt/rt/endpoint-detection · https://docs.soniox.com/stt/rt/manual-finalization

## 5. 요금 · 회당 비용
| 항목 | 내용 |
|---|---|
| 실시간 STT | $0.12 / 시간 |
| 토큰 | 오디오 입력 $2.00/1M(1시간 ≈ 3만) · context $4.00/1M · 출력 텍스트(번역 포함) $4.00/1M |
| 번역 별도 단가 | 문서에 없음 — FAQ 가 「추가 비용 없음」과 「토큰 과금」 둘 다 말함 |
| 회 단위 최소 과금 · 올림 | 문서에 없음 · 수동 확정 문서에 「스트림 전체 길이로 과금」 |
| 회당 추정 (7초) | 오디오 ≈ $0.00012 + context(사전 켬, 운영 크기 약 7~8천 자 ≈ 5.5~6.5천 토큰 — [soniox-tuning.md](soniox-tuning.md) B-5) ≈ $0.022~0.026 + 출력 텍스트 토큰(1차 실측에선 추정의 약 2배를 만든 쪽 후보) → **사전 끔 ≈ $0.0002(1차 실제 약 $0.0005) · 사전 켬 ≈ $0.02~0.03** (context 가 회마다 붙는다는 가정 · 실측 필요) |

출처 https://soniox.com/pricing

## 6. 한도
분당 요청 100 · 동시 스트림 10(콘솔에서 올림) · 스트림 최대 300분 · 무음 유지 20초. 출처 https://docs.soniox.com/stt/rt/limits-and-quotas

## 7. 평가에 붙이는 법 (정리)
- 모델 · 끝점 · 시드 .11 은 운영과 같게(stt-rt-v6). 방향은 운영(`two_way` ko ↔ L)과 달리 `one_way` + 원문 하나 strict. 사전 끔 = context 뺌.
- zh-Hant · yue 는 운영과 같은 처리(zh 로 보내고 번체 변환)로 잰다 — 문서상 미지원이라 결과에 표시.

## 8. 설정 대조 · 튜닝
문서와 실행기 · 운영 설정 대조, context 칸별 손잡이, 2차 조건 후보: [soniox-tuning.md](soniox-tuning.md)(2026-12-10).
