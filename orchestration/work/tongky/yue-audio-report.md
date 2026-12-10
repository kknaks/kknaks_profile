# 홍콩 광둥어 음성 준비·검수 보고

판정: **WARN**. 유료 호출 0. 실제 청취·ASR 미실시. 공통 config/manifest·입력·기존 음성을 수정하지 않았다.

## 배역

- 기존 승인3칸 보존, 신규13칸 제안, 미배정0칸.
- 총16칸에10개 고유 목소리를 사용한다. 같은 역할 안의 유사 나이대 재사용이며 직원/고객 ID 교집합0.
- 신규 연결이 필요한 고유 목소리 7개. 제공자 요율 모두1.0.
- 신규12칸의 정확한 decade 미확인. 특히50대는 middle_aged의 근사 배정이며,50대라고 확인한 것이 아니다.

| 배역 | 목소리 | ID | API 상태 | 나이 근거 |
|---|---|---|---|---|
| customer|남 20대 | CY - Calm & Friendly | SPRXwABrRtJGzRFBpO1H | 라이브러리 연결 필요 | 근사치 WARN |
| customer|남 30대 | Suuny Su - Energetic & Slightly Husky | pu1tF8vhX5qEx1v7a6UV | 라이브러리 연결 필요 | 30대 명시 |
| customer|남 40대 | Lucky Chan - Warm & Calm Customer Care | R5E9sH7cGUEbuu7YE7K7 | 라이브러리 연결 필요 | 근사치 WARN |
| customer|남 50대 | Yu Sir - Informative | 8aHKOFwU7r5OMcvyX2He | 라이브러리 연결 필요 | 근사치 WARN |
| customer|여 30대 | Lotus J - Storyteller | eVQGYWLFAYLvlBbvSyCs | 계정 사용 가능 | 근사치 WARN |
| customer|여 40대 | Aki | Deep & Suspenseful | xDISamJf8LV5rG5A2te1 | 라이브러리 연결 필요 | 근사치 WARN |
| customer|여 50대 | Aki | Deep & Suspenseful | xDISamJf8LV5rG5A2te1 | 라이브러리 연결 필요 | 근사치 WARN |
| staff|남 20대 | Chester - Dynamic & Engaged | QNw2aG63CKdVZC6Tafu1 | 계정 사용 가능 | 근사치 WARN |
| staff|남 50대 | Conrad - Friendly & Chill | m3H5X5MHcHEGcMyb4GG1 | 계정 사용 가능 | 근사치 WARN |
| staff|여 20대 | Cathy - Natural Hong Kong Cantonese | pyCpQJNpFBywhVAwOzn6 | 라이브러리 연결 필요 | 근사치 WARN |
| staff|여 30대 | Cathy - Natural Hong Kong Cantonese | pyCpQJNpFBywhVAwOzn6 | 라이브러리 연결 필요 | 근사치 WARN |
| staff|여 40대 | Stardust - Bright & Crisp Cantonese | zkYOlpu35Uz1kmuazAAC | 라이브러리 연결 필요 | 근사치 WARN |
| staff|여 50대 | Stardust - Bright & Crisp Cantonese | zkYOlpu35Uz1kmuazAAC | 라이브러리 연결 필요 | 근사치 WARN |

## 원어민 근거와 한계

실제 `/v1/shared-voices?language=yue&page_size=100` 결과7개와 `/v1/shared-voices?language=zh&accent=hong+kong+cantonese&page_size=100` 결과13개를 확인했다. 이전 Chinese 공통 코드 zh로 올라온 목소리 중 홍콩 광둥어 억양이 명시된 후보를 추가했다. Suuny Su는 제공자 설명에 early30s·authentic Hong Kong Cantonese가 명시돼 있다. 고객 중년 남성 Yu Sir/Lucky Chan과 여성 Aki는 legacy zh/hong kong cantonese 증거이며 yue/eleven_v4 verified-language 항목은 없어 새 생성 시 확인이 필요하다. Cantonese 억양의 보통화라는 뜻만 가진 후보·Singapore Cantonese는 선택하지 않았다.

Cathy는 이전 MCP에서middle-aged였지만 현재REST는young이다. 이번에는현재REST대로직원여20/30대에만근사배정했다. Wognlee는이전noise경고가있어제외했다. Aki는저음·극적인톤설명이있어고객상황표현에는사용가능하나청감검토가필요하다.

## 기술·텍스트 검사

174원문/디렉션/번역ID연결 PASS.3시범MP3 SHA와전체ffmpeg디코딩 PASS. 길이는 3.60~6.64초. 각파일44.1kHz모노MP3. 입력3개와공통config/manifest작업전후SHA동일.

영문·숫자·기호포함 90문장을발음위험으로표시했다. Elravie Re2O/Re2O Fine, THE CHAEUM, Ultherapy PRIME, ULKIN 같은영문브랜드는광둥어와영어코드전환이자연스러운지청취가필요하다. 단위數值(샷/유닛/cc/kJ),기간과범위,부정표현을빠뜨리지않는지다음생성검수에서확인한다. 번역문/tts문장을바꾸지않았다.

- F-005: 6
- F-008: 300
- F-009: FLX
- F-010: 300, 600
- F-011: POTENZA
- F-012: 50
- F-014: 2, cc
- F-015: Sofwave
- F-017: JUVELOOK
- F-018: O2Derm
- F-025: 40
- F-030: 2, 3
- F-035: 4
- F-036: Shurink
- F-044: 300
- F-046: 7
- F-047: Potenza
- P-002: Neuramis, Yvoire
- P-003: Elravie
- P-004: THE CHAEUM, Synpurl
- P-005: THE CHAEUM
- P-013: 2
- P-016: Nabota, Meditoxin, Botulax, Liztox, Xeomin, Allergan, Dysport
- P-017: Coretox, HITOX
- P-018: NEWLUX, The Toxin
- P-019: Letybo, Tyemvers
- P-023: 50, 30
- P-025: 100, 150, 200
- P-028: 4, 6
- P-032: Ultherapy, Ultherapy PRIME
- P-033: FLX, Thermage CPT
- P-036: Shurink Universe, Shurink Universe Eye, Shurink Universe Derma
- P-037: Oligio
- P-038: Doublo Gold, Shurink Universe
- P-039: ONDA, 50, ONDA
- P-040: Soprano Titanium, 30
- P-041: Sofwave, 100, VOLNEWMER, 300
- P-042: EXION, DENSITY
- P-043: EMFACE, TeslaFormer
- P-044: FORTRA
- P-045: Platinum PTT
- P-046: LDM, ULKIN, 6
- P-047: Miracle Thread, Everline, MINT Lift, TESSLIFT, Silhouette Soft
- P-048: 10, PicoSure, PicoWay
- P-049: PicoLight Black
- P-050: Laser Genesis
- P-051: RevLite, Clarity II, Excel V
- P-052: Fraxel
- P-053: Clear + Brilliant
- P-056: CO2
- P-058: BBL Hero, BBL Hero
- P-059: LED
- P-060: Potenza, Potenza pumping tip
- P-061: Secret RF, INTRAcel
- P-062: AGNES
- P-063: miraDry
- P-064: Cryocell
- P-065: Avalanche
- P-066: REJURAN Healer, REJURAN HB plus, REJURAN i
- P-067: REJURAN HB, REJURAN Healer
- P-068: Elravie Re2O, Elravie Re2O Fine
- P-069: Re2O
- P-070: Revive
- P-071: SKINVIVE by JUV, DERM
- P-072: BelPN, REJURAN
- P-073: Cellcore, 5, cc
- P-074: Exoje
- P-075: HILO WAVE, REJURAN
- P-076: Lilied, Celestella, Injucell, Epitique
- P-077: Halfcelline
- P-078: Dermashine
- P-079: Juvelook, Juvelook Volume, Juvelook Skin
- P-080: Olidia 120, Olidia 365
- P-082: Glovella, AestheFill
- P-083: Belacolin
- P-084: PRP
- P-085: Mycell, Cellpia, RegenACR
- P-086: SF Injection, CureSkin, MetaCell , MCT
- P-087: ASCEplus, EXOSOME SKIN
- P-088: Lajuness
- P-089: Lala Peel, Black Peel, Pink Peel, Yes Peel
- P-090: Pumpkin Peel
- P-092: Plapeel
- P-094: O2Derm
- P-095: Ionzyme
- P-096: Sono, SonoCare
- P-099: HydraFacial, Aqua Peel, Aqua Peel
- P-101: B1
- P-106: Hiju
- P-112: 5

## 비용·다음 단계

태그포함전체7377자,시범제외7244자. 시범은133자에53크레딧이었으므로동일관측비율의단순추정은2886.7크레딧이다. 이는제공자견적/요금보장이아니다. 전체예산결정뒤라이브러리연결·언어별실행·자동검수·청취를진행한다.

근거API문서: https://elevenlabs.io/docs/api-reference/voices/voice-library/get-shared · https://elevenlabs.io/docs/api-reference/voices/get · https://elevenlabs.io/docs/api-reference/text-to-speech/convert


## 실제 전체 생성·전수 기술 검수 완료 (2026-12-09T05:43:12.776522+00:00)

사용자 업그레이드 및 코디 예산 배정 뒤 언어별 runner를 한 번 실행했다. 신규 **171개** 생성, 기존 시범 **3개** 재사용, 총 **174개**다. 실패/누락/없는 ID/중복 요청/길이 이상 **0**. SHA174/174, 전체ffmpeg디코딩174/174,44.1kHz모노MP3형식174/174,정답·tts_text·설정·목소리·요청fingerprint대조174/174 PASS. 입력3개와광둥어시범3개의baseline해시모두유지됐다. 전역manifest/config/다른언어파일은수정하지않았다.

길이 1.36~12.24초, 총847.92초. 고유목소리10개로16배역고정,직원/고객voiceID교집합0.174개모두Git제외확인.

요청별history비용171/171대조완료: **신규3,189크레딧**, 시범53포함 **총3,242크레딧**. cap14,488아래다. 계정전체사용량즉시증분과차이가있어개별request_id의history청구합계를사용한다.

산출물: `audio-state/yue/manifest-yue.json`, `validation-yue.json`, `technical-review-yue.json`. 코디가전역manifest에합치기전에는언어별state를보존해야한다.

**청취/ASR미실시,언어품질은WARN유지.** legacy zh/hong kong cantonese3명(Yu Sir,Lucky Chan,Aki)에대해홍콩광둥어provider근거는확인했지만yue/eleven_v4독립검증항목이없다. 실제요청은language_code=yue로정상생성됐으나이를원어민억양·브랜드발음청취통과라고기록하지않는다. 나이근사치경고도유지한다.
