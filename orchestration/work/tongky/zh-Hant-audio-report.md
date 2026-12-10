# 대만 보통화 음성 준비·검수

현재 판정: **전체 174개 생성 완료 · 기계 검사 PASS · 직접 청취/ASR 미실시 및 나이 근사치 WARN.**

최종 결과는 맨 아래 「전체 생성 완료」 절이다. 아래 준비·비용 추정·연결 필요 기록은 최초 준비 단계 당시의 이력이며, 이후 코디가 라이브러리를 연결하고 생성 권한을 부여했다.

- 확정 입력 174문장 ID 연결: PASS. 기존 시범 3개 TTS 입력·SHA·전체 디코딩: PASS. 공통 config/manifest 및 data SHA 불변.
- 실제 대만 억양 catalog 84개 중 신규 배역 13개를 제안. 기존 배역 3개 보존. 전체16개 voice ID와 직원/고객 집합 분리, 성별·대만 억양 근거 누락 0.
- 신규 라이브러리 연결 필요 13개. 나이 근사치 12개. staff 남20대 Chen은 이름에 23세가 명시됐고, 나머지는 정확한 10년 단위 연령이 보장되지 않는다.

| 배역 | 목소리 | 나이 근거 | 계정 연결 |
|---|---|---|---|
| staff|남 20대 | Chen - 23 years old Male | 23세 명시 | 추가 필요 |
| staff|남 50대 | Chih Wei - Taiwanese Explainer & Host | 근사치 WARN: middle_aged | 추가 필요 |
| staff|여 20대 | Kate - Clear & Warm Taiwan Mandarin | 근사치 WARN: young | 추가 필요 |
| staff|여 30대 | Tiffy - Taiwanese Bilingual Narrator | 근사치 WARN: young | 추가 필요 |
| staff|여 40대 | Ling - Steady, Calm and Grounded | 근사치 WARN: middle_aged | 추가 필요 |
| staff|여 50대 | Jui - Calm, Warm & Pleasing  | 근사치 WARN: middle_aged | 추가 필요 |
| customer|남 20대 | Yu - Chill and Real, Like a Friend | 근사치 WARN: young | 추가 필요 |
| customer|남 30대 | Andrew Wang - Natural & Clear | 근사치 WARN: young | 추가 필요 |
| customer|남 40대 | Kai-Xuan - Dubbing | 근사치 WARN: middle_aged | 추가 필요 |
| customer|남 50대 | Adam - Taiwan Mandarin | 근사치 WARN: middle_aged | 추가 필요 |
| customer|여 30대 | FangYi - Warm Taiwanese Mandarin | 근사치 WARN: young | 추가 필요 |
| customer|여 40대 | Jadestone - Podcast & Storytelling | 근사치 WARN: middle_aged | 추가 필요 |
| customer|여 50대 | Jane - Low, Calm and Slow | 근사치 WARN: middle_aged | 추가 필요 |

## 검수 범위

| 검사 | 결과 |
|---|---|
| 파일·해시·디코딩 | 기존 대만 시범 3개 PASS |
| 텍스트·metadata | 174개 ID/원문 불변, 대만 억양/성별 metadata 대조 |
| ASR | 미실시 — 유료 호출 금지 |
| 직접 청취 | 미실시 — 원어민 억양·나이·말투·브랜드 발음 판정 보류 |

## 발음 확인 대상

영문·숫자·기호가 든 문장 88개를 proposal의 pronunciation_risks에 원문 그대로 기록했다. 번역문은 수정하지 않았다.

- 우선 청취: P-068의 Elravie Re2O / Re2O Fine. 영어 브랜드와 중국어 조사 경계 및 숫자 2를 제품명 일부로 읽는지 확인.
- 실제 번역 원문 확인 예시: P-033「鳳凰電波Thermage FLX是比黃金電波Thermage CPT更新的版本，施作時間較短，也比較不痛。」 / P-046「LDM也叫水滴拉提，用ULKIN機器做6分鐘左右。」 / P-051「RevLite、Clarity II、Excel V是用在色素或血管的雷射。」 / P-056「除痣用CO2雷射，小顆的痣按顆數計算。」 / P-058「臉部BBL Hero可以同時改善膚色跟膚質，身體BBL Hero是做在背部或手臂。」 / P-080「Olidia 120跟Olidia 365的維持時間不一樣。」 — 이 표기를 소리 낼 때 영어·숫자·중국어 경계가 자연스러운지 확인한다.
- 숫자 용량·샷·기간은 수치 누락/변경이 없는지, 부정·권고 표현이 그대로 소리 나는지 들어봐야 한다. 간체/번체 표기 자체는 대만 억양을 보장하지 않으므로 voice metadata 대조와 청취를 별도로 둔다.

ID 목록: F-005, F-008, F-010, F-012, F-014, F-018, F-025, F-030, F-035, F-036, F-043, F-044, F-045, F-046, P-002, P-003, P-004, P-005, P-013, P-016, P-017, P-018, P-019, P-023, P-025, P-028, P-032, P-033, P-034, P-035, P-036, P-038, P-039, P-040, P-041, P-042, P-043, P-044, P-045, P-046, P-047, P-048, P-049, P-050, P-051, P-052, P-053, P-056, P-058, P-059, P-060, P-061, P-062, P-063, P-064, P-065, P-066, P-067, P-068, P-069, P-071, P-072, P-073, P-074, P-075, P-076, P-077, P-078, P-079, P-080, P-082, P-083, P-084, P-085, P-086, P-087, P-088, P-089, P-090, P-092, P-094, P-095, P-096, P-098, P-099, P-101, P-106, P-112

## 비용과 다음 단계

- 태그 포함 전체 7,515자, 시범 제외 7,379자. 대만 시범 실제 이력 합 54크레딧 / 136자.
- 시범 관측 비율 단순 적용 약 2,929.90크레딧. 제공자 확정 견적이 아니며 나머지 배역의 단가/정규화/요율 차이를 보장하지 않는다.
- 조회 시점 계정 잔여 23,575크레딧. 전체 7언어 예산은 코디네이터가 합산한다.
- 생성 전: 코디가 배역 제안을 검토·연결하고 모델 접근성/요율을 확인한 뒤 별도 생성 지시. 신규 배역은 음성을 아직 생성하지 않았으므로 청취 통과로 표시하지 않는다.

## 조회 근거

- 인증된 GET /v1/shared-voices?language=zh&accent=taiwan%20mandarin&page_size=100: 84개 대만 억양, has_more=false.
- GET /v1/voices 및 선택 voice의 GET /v1/voices/{voice_id}: 계정 사용 가능 여부를 확인. voice_not_found는 계정 추가 필요로 기록.
- GET /v1/user/subscription: 계정 사용량 읽기만 실시. 유료 POST는 한 번도 호출하지 않았다.

## 전체 생성 완료 — 2026-12-09T05:36:27.037376+00:00

- 신규 **171개 생성**, 기존 시범 **3개 재사용**, 합계 **174개**. 실패·누락·다른 ID·전체 디코딩 실패 모두 **0개**.
- 174개 reference_text·tts_text·voice_id·model·settings·SHA를 생성 계획에 대조해 모두 일치. MP3/44.1kHz/mono 확인.
- 배역 키 16개는 각각 고정 voice ID 하나, 직원/고객 목소리 교집합 0. 대만 보통화 API language_code는 zh이며 voice metadata의 대만 억양을 유지했다.
- 길이 **2.00~14.72초**, 총 **872.72초**. 0초·0.8초 미만·60초 초과 파일 0개.
- 신규171 요청별 provider history request_id/model/voice/text 일치 **171/171**. 신규 청구 **3,242크레딧**, 기존 시범 **54**, 대만어 전체 합 **3,296크레딧**. 배정 상한14,758 이내. 계정 전체 증감은 다른 언어 동시 사용을 포함하므로 위 요청별 합을 비용 기준으로 쓴다.
- data 3개 SHA와 기존 대만 시범3개 SHA 보존. 전역 manifest·voice-config·다른 언어는 수정하지 않았다.
- 판정: **기계 검사 PASS / 실제 청취·ASR 미실시 / 나이 근사치 WARN 유지**. 실제 발음·억양·말투·속도·음성 누락 여부를 사람이 전부 들었다고 주장하지 않는다. 추가 ASR 과금은 0.
- 구조화 검증: `audio-state/zh-Hant/verification-zh-Hant.json`. runner validation 결과와 shard manifest도 같은 state 폴더에 저장. 최종 전역 manifest 병합은 코디네이터 담당.
