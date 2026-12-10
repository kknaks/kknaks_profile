# 태국어 음성 준비·검수 보고

판정: **기술 검사 PASS / 청취·정확한 나이 확인 WARN. 태국어 174개 생성 완료(신규 171개 + 승인 시범 3개 재사용).**

## 최종 생성·검증 결과 (2026-12-09)

| 항목 | 결과 |
|---|---:|
| 전체 MP3 | 174 |
| 신규 TTS / 시범 재사용 | 171 / 3 |
| ID 누락 / 없는 ID / 실패 | 0 / 0 / 0 |
| 전체 ffmpeg 디코딩 실패 / SHA 불일치 | 0 / 0 |
| 배역 voice_id 불일치 / reference·tts_text 불일치 | 0 / 0 |
| Thai 성별 종결어 불일치 / 직원·고객 목소리 중복 | 0 / 0 |
| 서로 다른 실제 voice_id | 16 |
| 길이 범위 / 중앙값 | 1.84~13.36초 / 4.8초 |
| 총 길이 | 887.6초 (약 14분 48초) |
| 비정상 길이(<0.8초 또는 >60초) | 0 |
| 신규 요청별 실제 크레딧 | 5,864 (history 171/171 매칭) |
| 시범 포함 Thai 실제 크레딧 합계 | 5,958 |
| 전체/신규 TTS 입력 문자 | 13,552 / 13,317 |
| 배정 cap | 26,634 |

생성 명령은 한 번 실행했고 exit 0으로 종료했다. `validate --stage full --lang th --state-dir .../audio-state/th`도 PASS(174/174)였다. 시범 F-012/F-037/P-068의 기존 바이트와 세 data 입력의 SHA256을 보존했다. 별도 검사에서 모든 파일을 ffmpeg로 끝까지 디코딩하고, 각 sentence_id의 승인된 Thai reference·tts_text·voice_id·성별 종결어를 대조했다.

신규 state: `audio-state/th/manifest-th.json` · `casting-th.json` · `validation-th.json` · `technical-verification-th.json`. 음성은 `para/projects/summer-star/interpret-pwa/eval/audio/th/`에 있다. 전역 manifest와 voice-config 및 다른 언어는 수정하지 않았다. 전역 merge는 코디가 수행한다.

계정 전체 snapshot 증가는 동시 작업 영향을 포함하므로 이 언어의 청구로 사용하지 않는다. 위 5,864는 신규 171개 request_id에 연결된 history delta 합계이고, 5,958은 이전 시범 3개의 94를 더한 역사적 합계다. 외부 ASR·직접 청취 미실시, 정확한 나이와 브랜드 발음·억양 평가는 WARN을 유지한다.

## 수행 범위
- 확정 태국어 174문장과 방향 174행을 대조했다. 번역/원문/디렉션/공통 설정/manifest/기존 MP3는 수정하지 않았다.
- 실제 ElevenLabs MCP 태국어 목록 65행(중복 제거 62개)과 읽기 전용 REST 목록/voice 조회로 후보의 존재·요율·계정 접근 여부를 확인했다.
- 기존 승인 배역 3개는 그대로 보존하고, 남은 13개 배역만 제안했다. 16개 voice ID가 모두 다르며 직원/고객 집합 교집합은 0이다.
- 준비 시점 제안한 13개는 실제 공유 라이브러리에 존재했으나 계정에 미등록 상태였다. 생성 승인 후 공개 owner ID/voice ID로 13개를 무료 연결하고 GET voice로 Thai·성별·요율 1.0·접근성을 검증해 casting-th.json에 기록했다. 기존 saved 태국어 목소리 3개는 그대로 유지했다.
- 준비 단계에서는 유료 생성/전사 0회였다. 이후 사용자 승인과 Creator 잔여 크레딧 확인 후 REST TTS 171개를 생성했다. ASR 추가 과금과 MCP 생성 도구 호출은 하지 않았다.

## 배역

| 배역 | 실제 목소리 이름 | 접근 상태 | 나이 근거 한계 |
|---|---|---|---|
| customer|남 20대 | MHEE POOH - Smiley, Warm, Cheeky | 라이브러리 연결·접근성 검증 완료 | 정확한 나이는 metadata 설명 범위 |
| customer|남 30대 | Dream – Warm Thai Narrator | 라이브러리 연결·접근성 검증 완료 | 정확한 나이는 metadata 설명 범위 |
| customer|남 40대 | Kirin - Natural Thai Male | 라이브러리 연결·접근성 검증 완료 | 정확한 나이는 metadata 설명 범위 |
| customer|남 50대 | Patinya – Calm Thai Narrator & Explainer | 라이브러리 연결·접근성 검증 완료 | 50대 근사치 |
| customer|여 20대 | Beam - Thai Social Media | 유지·계정 사용 가능 | 정확한 나이는 metadata 설명 범위 |
| customer|여 30대 | Mira - Natural Young Thai Female | 라이브러리 연결·접근성 검증 완료 | 정확한 나이는 metadata 설명 범위 |
| customer|여 40대 | Nora – Calm Thai Female | 라이브러리 연결·접근성 검증 완료 | 정확한 나이는 metadata 설명 범위 |
| customer|여 50대 | Anotai | 라이브러리 연결·접근성 검증 완료 | 50대 근사치 |
| staff|남 20대 | Pycarrot - Warm Thai Podcast Host | 라이브러리 연결·접근성 검증 완료 | 정확한 나이는 metadata 설명 범위 |
| staff|남 30대 | Krit | 유지·계정 사용 가능 | 정확한 나이는 metadata 설명 범위 |
| staff|남 40대 | Varungarn - Calm & Friendly | 유지·계정 사용 가능 | 정확한 나이는 metadata 설명 범위 |
| staff|남 50대 | Duang - Deep, Engaging Storyteller | 라이브러리 연결·접근성 검증 완료 | 50대 근사치 |
| staff|여 20대 | Nara - Professional Educational Voice | 라이브러리 연결·접근성 검증 완료 | 정확한 나이는 metadata 설명 범위 |
| staff|여 30대 | Alisa – Warm, Natural & Professional | 라이브러리 연결·접근성 검증 완료 | 정확한 나이는 metadata 설명 범위 |
| staff|여 40대 | Nikita - Polished Thai Broadcaster | 라이브러리 연결·접근성 검증 완료 | 정확한 나이는 metadata 설명 범위 |
| staff|여 50대 | Nareerat - Warm Thai Storyteller | 라이브러리 연결·접근성 검증 완료 | 50대 근사치 |

제공자의 young/middle-aged/mature가 정확한 20·30·40·50대를 보장하지 않는다. 특히 네 개의 50대 배역은 명시적으로 **approximate/WARN**다. Dream은 설명에 mid-30s가 명시되어 고객 남30대 근거가 상대적으로 명확하다. 기존 Krit의 early30s, Beam의 early20s는 승인된 설명을 유지한다. 나머지 근사 배정은 청감 확인이 필요하다.

## 태국어 텍스트/성별 검사
- 174문장 모두 태국어 번역이 있고 원문 ID와 연결된다.
- 남성 배역의 여성 종결어(ค่ะ/คะ): 0개. 여성 배역의 남성 종결어(ครับ): 0개. 종결어가 전혀 없는 문장: 0개.
- 원문 Thai reference 문자열 10,621자. 말투/속도 태그를 포함한 TTS 입력 13,552자. 승인 시범 입력 235자를 제외한 미생성 입력 13,317자.
- 숫자/영문/기호가 들어간 발음 위험 문장은 86개다. 모든 목록은 JSON의 pronunciation_risk_sentence_ids에 남겼다. 정답 문자열을 수정하거나 tts_text override를 확정하지 않았다.

우선 청취/ASR 대조할 항목:

| ID | 확인할 표현 | 위험 |
|---|---|---|
| F-008, F-044 | Ultraformer MPT / SHURINK UNIVERSE / 300 ช็อต | 긴 브랜드 코드 전환·약어·수치 |
| P-004, P-005 | THE CHAEUM / Synpurl | 영문 표기에서 한국 브랜드 발음이 갈릴 수 있음 |
| P-032 | Ultherapy PRIME | 브랜드+영문 모델명 |
| P-046 | LDM / ULKIN / 6 นาที | 약어·브랜드·시간 |
| P-051 | RevLite / Clarity II / Excel V | 로마 숫자 II와 영문 V |
| P-053 | Clear + Brilliant | +를 어떤 소리로 읽는지 |
| P-056 | CO2 | 숫자가 포함된 약어 |
| P-066, P-067 | REJURAN HB plus / i / Healer | HB·i·제품명 구분 |
| P-068, P-069 | Elravie Re2O / Re2O Fine | 숫자2와 대문자O, 승인 시범 P-068 재사용 |
| P-080 | Olidia 120 / 365 | 두 제품 번호 보존 |
| P-085, P-086, P-087 | RegenACR / MetaCell (MCT) / ASCEplus | 약어와 괄호 중복 낭독 여부 |
| F-030, P-023, P-025, P-028 | 2-3일 대응 범위·50/30·100/150/200·4/6 | 범위·수치가 생략/합쳐지지 않는지 |

Thai reference는 이미 승인된 정답이다. 자연스러운 발음을 위해 대체 표기가 필요하면 정답을 바꾸지 말고 언어/문장별 TTS override만 제안해야 한다. 이번 판에서는 실제 청취가 없으므로 override를 만들지 않았다. 태국어 받아쓰기 검수는 띄어쓰기를 단순 WER 단위로만 쓰지 말고 CER/문자 정규화와 수치/브랜드 별도 대조를 병행하는 것이 적합하다.

## 승인 시범 3개 기술 검사

| ID | 초 | sample rate / channels | 전체 디코딩·SHA |
|---|---:|---|---|
| F-012 | 4.16 | 44100 / 1 | PASS |
| F-037 | 4.8 | 44100 / 1 | PASS |
| P-068 | 7.68 | 44100 / 1 | PASS |

ffprobe와 ffmpeg 전체 디코딩을 수행했고 세 파일 SHA256이 기존 manifest와 일치했다. 파일 헤더/길이 검사는 발음/억양/단어 누락을 보장하지 않는다. 사용자가 앞서 승인한 파일을 변경하지 않았다. data의 세 원본 SHA256도 manifest와 일치한다.

## 비용·실행 준비
- 실제 후보 voice rate는 모두 1.0이다. 현재 보수적 1크레딧/TTS문자 기준 미생성 Thai 계획량은 13,317크레딧이지만 이는 공급자 견적이 아니다. 태그/언어별 과금 정규화/모델 할인은 실제 API 청구와 다를 수 있다.
- 기존 Thai 시범의 request-linked history 청구 합계는 94크레딧이다. 이 비율을 전체 과금 보장치로 쓰면 안 된다.
- 전체 7언어 예산 예약/진행 결정은 코디가 담당했다. 본 워커는 크레딧 구매/플랜 변경을 하지 않았으며, 승인된 cap 26,634 안에서 Thai TTS 171개만 생성했다. 전사는 하지 않았다.

## 검사 범위 구분
| 종류 | 상태 |
|---|---|
| 입력 연결·태국어 종결어·성별·배역 중복·SHA | 실시·PASS |
| 영문 브랜드/숫자 TTS 위험 검토 | 텍스트 기준 실시·WARN |
| 기존 시범 MP3 길이·전체 디코딩 | 실시·PASS |
| ASR 받아쓰기 대조 | 미실시 (유료 호출 금지) |
| 원어민 억양·나이 청감·브랜드 발음 직접 청취 | 미실시 |

후속 검수 권고: 숫자/영문 브랜드 위험 86문장을 중심으로 원어민 청취 또는 별도 승인된 ASR 대조. 본 작업에서 전사·직접 청취는 하지 않았다.
