# 영어 음성 생성·검수 결과

최종 판정: **기계 검사 PASS / 실제 발음·억양 검수 WARN(미실시)**.

사용자의 전체 생성 승인과 코디네이터의 영어 cap 32,782 배정에 따라 신규 171개를 생성했다. 승인된 시범 3개는 재생성하지 않고 그대로 재사용했다. ASR 및 별도 청취를 위한 추가 유료 호출은 하지 않았다.

| 검사 | 결과 |
|---|---|
| 파일 수 | 영어 174개 = 신규 171 + 시범 3 |
| 문장 ID | 누락 0, 없는 ID 0, 중복 0 |
| 실패 / needs_review | 0 / 0 |
| SHA256 / 전체 ffmpeg 디코딩 | 각각 174개 PASS |
| 배역 일관성 | 174개 모두 고정 voice_id와 일치 |
| 직원·고객 목소리 겹침 | 0개, 실제 사용 목소리 16개 |
| 길이 | 최소 2.00초, 최대 13.12초, 합계 928.72초 |
| 비정상 길이(<0.8초 또는 >60초) | 0개 |
| 입력 3파일·기존 영어 시범 3개 | SHA256 불변 |
| MP3 Git 제외 | 174개 모두 적용 |
| 키 노출 검사 | 자기 산출물에 키 문자열 0개 |

## 비용

- 신규 영어 TTS 입력: 16,391자. 신규 171개 요청과 연결된 history의 실제 사용량 합계 **7,211크레딧**.
- 기존 영어 시범 3개의 121크레딧까지 포함한 영어 174개 총 사용량: **7,332크레딧**.
- 배정 상한 32,782 이내. 계정 사용량 전후 차이는 다른 언어의 동시 사용을 포함하므로 영어 비용으로 쓰지 않았다.
- 신규 171개 모두 요청별 history 사용량이 확인됐으며 비용 누락 0개다.

## 산출물과 통합

- [신규 배역 overlay](audio-state/en/casting-en.json): 기존 시범 3칸을 제외한 13칸만 포함. 무료 라이브러리 연결과 실제 GET 재확인을 마쳤다.
- [영어 신규 manifest](audio-state/en/manifest-en.json): 신규 171개와 request-linked 비용.
- [영어 validation](audio-state/en/validation-en.json): 기존 시범 포함 174개 검사 PASS.
- MP3: `para/projects/summer-star/interpret-pwa/eval/audio/en/<sentence_id>.mp3`.

전역 voice-config.json/manifest.json은 이 워커가 수정하지 않았다. 최종 통합은 코디네이터가 수행한다. 전체 생성은 한 번 실행했고 생성 실패에 따른 재실행은 없었다. 앞선 무료 목소리 연결 준비가 중단됐다가 사용자의 정정 지시 후 GET으로 이미 연결된 상태를 확인하며 재개한 기록은 음성 유료 요청과 무관하다.

## 검수 한계

직접 청취 및 ASR은 **미실시**다. 따라서 브랜드 이름·숫자·약어가 실제로 정확하게 읽혔는지, 지시 태그가 자연스럽게 반영됐는지, 억양·인지 나이가 적절한지는 이번 파일 검사로 보장할 수 없다. 아래 준비 단계의 고위험 항목을 우선 청취 대상으로 남긴다. 공급자의 decade 설명이 없는 배역은 여전히 나이 근사 배정이며, 이를 정확한 나이의 검증 완료로 간주하지 않는다.

---

# 준비 단계 기록 — 영어 배역 제안

판정: **WARN — 배역 제안과 파일/텍스트 검사는 완료, 신규 음성 생성·ASR·청취는 미실시.**

이 작업은 내장 서브에이전트의 준비 단계다. 유료 API 호출과 공통 설정/manifest 수정은 하지 않았다.

## 배역 제안

- 기존 시범 배역 3개 보존, 미배정 13개 제안. 합계 16개 배역/16개 실제 voice ID, 직원/고객 간 중복 0개.
- 현재 계정에서 바로 사용 가능한 신규 후보 4개, 공개 라이브러리 연결이 필요한 후보 9개. 조회된 요율은 모두 1.0.
- 신규 후보 중 정확한 10년 나이대 설명을 찾지 못한 것은 4개다. young/middle_aged만으로 정확한 나이를 단정하지 않았다.

| 배역 | 제안 목소리 | 나이 근거 | 계정 연결 |
|---|---|---|---|
| staff|남 20대 | Liam - Energetic, Social Media Creator | approximate: provider age=young only; exact decade not verified | 있음 |
| staff|남 50대 | Brandon - Warm, Calm American Narrator | provider_description_decade_specific | 공개 라이브러리 추가 필요 |
| staff|여 20대 | Mary - Sweet, Warm, Direct, Neutral American | approximate: provider age=young only; exact decade not verified | 있음 |
| staff|여 30대 | Leslie - Confident & Friendly | provider_description_decade_specific | 공개 라이브러리 추가 필요 |
| staff|여 40대 | Dr Jackie Demko - Conversational | provider_description_decade_specific | 공개 라이브러리 추가 필요 |
| staff|여 50대 | Delmecia - Narrator | provider_description_decade_specific | 공개 라이브러리 추가 필요 |
| customer|남 20대 | Mark - Natural Conversations | approximate: provider age=young only; exact decade not verified | 있음 |
| customer|남 30대 | Michael - Friendly American | provider_description_decade_specific | 공개 라이브러리 추가 필요 |
| customer|남 40대 | Chris - Charming, Down-to-Earth | approximate: provider age=middle_aged only; exact decade not verified | 있음 |
| customer|남 50대 | John | provider_description_decade_specific | 공개 라이브러리 추가 필요 |
| customer|여 30대 | Mid-30s Female, Intimate, Calming, Light Rasp | provider_description_decade_specific | 공개 라이브러리 추가 필요 |
| customer|여 40대 | TJ - Calm, Friendly | provider_description_decade_specific | 공개 라이브러리 추가 필요 |
| customer|여 50대 | Rike Fischer - Quiet, Calm and Smooth | provider_description_decade_specific | 공개 라이브러리 추가 필요 |

## 파일·연결 검사

- 원문/디렉션/번역 174개 ID 연결 일치. 영어 번역 174문장 전체를 읽고 숫자/단위/브랜드/부정 표현의 TTS 위험을 검토했다. 승인된 번역문은 고치지 않았다.
- 시범 3개 모두 SHA256 일치, ffprobe 정상 길이, ffmpeg 전체 디코딩 통과.

| 시범 | 길이(초) | 디코딩·SHA |
|---|---:|---|
| F-012 | 4.80 | PASS |
| F-037 | 5.36 | PASS |
| P-068 | 9.28 | PASS |

## 생성 뒤 우선 확인할 발음

| 문장 | 확인 대상 | 위험·확인 방법 |
|---|---|---|
| F-008/F-044/P-036/P-038 | Shurink Universe, Ultraformer MPT | 원제품명과 괄호 모델명이 모두 읽히는지 확인. MPT 초기음 단위 구분. |
| F-009/P-033 | Thermage FLX/CPT | 약어는 문자 단위로 분명히 들리는지 확인. 두 모델을 혼동하지 않아야 한다. |
| F-012/P-016 | Xeomin, Nabota, Meditoxin, Botulax, Liztox, Dysport | 생소한 브랜드명 발음 확인. 승인된 F-012는 재생성하지 않는다. |
| F-014/P-073 | 2cc, 5cc | 두/다섯 cc로 수치·단위가 보존되는지 확인. |
| P-004/P-005 | THE CHAEUM, Synpurl | 대문자 브랜드를 낱글자로 읽거나 CHAEUM 음절이 무너질 가능성. 듣기 전 보정하지 않는다. |
| P-032 | Ultherapy PRIME, SMAS | PRIME은 일반 영어 단어, SMAS는 현장 약어 발음 확인 필요. |
| P-045/P-046/P-058/P-059/P-084/P-085/P-086 | PTT, LDM, BBL, LED, PRP, RegenACR, MCT | 약어가 빠지거나 다른 단어로 합쳐지지 않는지 확인. ULKIN 고유명 발음도 확인. |
| P-051/P-053/P-056 | Clarity II, Excel V, Clear + Brilliant, CO2 | II는 제품 버전 숫자, V는 문자, +는 브랜드 연결, CO2는 씨오투라는 구별이 필요. |
| F-018/P-066/P-067/P-068/P-069/P-094 | O2Derm, REJURAN HB plus, REJURAN i, Elravie Re2O Fine | 문자/숫자 혼합 제품명 주의. 승인된 P-068 시범은 보존. REJURAN i의 i가 사라지지 않는지 확인. |
| P-070/P-071/P-072/P-075/P-076/P-077/P-087/P-088 | Profhilo, SKINVIVE by JUVÉDERM, BelPN, HILO WAVE, Lilied, Halfcelline, ASCEplus, Lajuness | 대소문자·혼합형 고유명 발음 위험. ASCE의 약어/브랜드 호칭을 확인. |
| P-080 | Olidia 120 / 365 | 제품 숫자 두 개를 구별하고 누락하지 않아야 한다. |
| P-101 | IV, vitamin B1, alpha-lipoic acid, glycyrrhizin | 긴 열거문과 의약 성분의 누락·음절 오류 확인. 성분 정보의 임상 타당성 자체를 검증한 것은 아니다. |
| F-013/F-020/F-021/F-041/F-042/F-045/F-049/F-050/P-118/P-119 | 부정·제약·안전 관련 표현 | not, avoid, if, must 등의 누락/추가를 우선 탐지한다. |

숫자가 포함된 문장 ID: F-005, F-008, F-010, F-012, F-014, F-018, F-025, F-030, F-035, F-044, P-015, P-023, P-025, P-028, P-039, P-040, P-041, P-046, P-048, P-056, P-068, P-069, P-073, P-080, P-094, P-101, P-112.

대체 발음 표기나 IPA는 실제 생성 결과에서 오류가 확인된 뒤 tts_text 또는 pronunciation_overrides에만 적용해야 한다. 정답 번역 JSON은 불변이다.

## 비용과 미결

- 영어 정답 텍스트: 13,760자. 지시 태그 포함 TTS 입력: 16,691자. 시범 제외 남은 입력: 16,391자.
- 영어 시범 300자에 대한 history 청구 121크레딧. 같은 관측 비율을 단순 적용하면 남은 영어는 약 6,611크레딧이지만 실제 청구 보장이 아니다.
- 조회 시 계정 잔여 23,575크레딧. 이는 모든 언어가 공유하는 계정 예산이므로 영어 워커가 독립적으로 전액을 소비하면 안 된다.
- 신규 후보의 라이브러리 연결과 모델 사용 가능 여부/단가를 실제 생성 전에 확인해야 한다. 후보 9개의 공개 owner ID는 제안 JSON에만 기록했으며 API 키는 어떤 출력에도 넣지 않았다.
- 기계 검사: 실시. 174문장 텍스트 검토: 실시. ASR 전사: 미실시. 직접 청취/원어민 억양 검수: 미실시. 메타데이터로 원어민 미국 영어라고 분류했을 뿐 실제 생성 발음·억양의 통과 판정은 아직 아니다.

## 원본 보존

- `data/ko-sentences.json` SHA256 전후 동일: `90affce87c463e4a21025f3dcdc02e96b87e5c438455cadab53e2fbf6aa121dc`
- `data/ko-directions.json` SHA256 전후 동일: `e076a28ccb7473b69a2d6b0b9ab1486ae0021be05a9aa0f767c2f5771b3eb1b5`
- `data/ko-translations.json` SHA256 전후 동일: `3224a70ecf790ab79b82c09624e532633e126d3461dc6e09a692ee8918bcb0af`
- `audio/voice-config.json` SHA256 전후 동일: `0885fab9de6e14a3cab4aec5c2278e364c1900eb8019d763773c4eb1d492f8dc`
- `audio/manifest.json` SHA256 전후 동일: `1916d1dae9ea1f7a3e9f7ebb106941a300f14d24b0fc1819d8c5596e456ff322`
