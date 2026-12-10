# 일본어 음성 생성·검수 완료 보고

기술 검사 **PASS**, 청취·연령감·브랜드 발음 한계를 포함한 전체 판정 **WARN**.

- 신규 **171개 생성**, 기존 시범 **3개 재사용**, 총 **174개**. 생성 실행 1회, 실패 0, 불명확한 요청 재과금 0.
- 생성 위치: `para/projects/summer-star/interpret-pwa/eval/audio/ja/<sentence_id>.mp3`.
- 174개 ID 누락·중복 0, 중복 request_id 0. 전수 SHA·전체 디코딩·MP3 44.1kHz mono 검사 통과.
- 원문 reference_text·실제 요청 tts_text·배역별 voice_id·모델·settings 전수 일치. 고유 목소리16개, 직원/고객 목소리 겹침0.
- 길이 2.16~13.84초, 합계 948.08초. 0.8초 미만/60초 초과0, 완전 무음·극저음량(max<-35dB)0.
- `data/`3개·공통voice-config·공통manifest·기존시범3개 SHA 보존. 다른 언어·전역 manifest/config 수정 없음.
- 신규 TTS 문자 **9,053자**. 신규 요청별 history 청구 **4,080크레딧**; 시범85 포함 일본어 전체 **4,165크레딧**. 모든174개 요청의 history 비용 확인.
- 계정 전체 사용량 증가는 동시 실행된 다른 언어를 포함하므로 일본어 비용으로 사용하지 않았다. 승인 cap18,106 대비 신규4,080 사용.

## 검수 근거

- `audio-state/ja/manifest-ja.json`: 신규171개 요청·파일 원장.
- `audio-state/ja/validation-ja.json`: 실행기 언어별 검증 PASS.
- `audio-state/ja/detailed-validation-ja.json`: 174개 전수 디코딩·음량·SHA·배역/텍스트/요청 중복 및 비용 검사.

## 남아 있는 청취 확인

실제 청취와 ASR은 **미실시**다. 숫자·영문 브랜드가 요청 텍스트에 정확히 들어갔다는 것과 실제 발음이 정확하다는 것은 구분한다. THE CHAEUM·ULKIN·Ultherapy PRIME·ASCEplus 등은 준비단계 위험 목록을 따라 청취할 필요가 있다. 신규9개 배역은 정확한 나이대가 metadata로 확인되지 않는 근사/범위 배정이며, 근거를 casting proposal에 보존했다. 시범 P-068은 사용자 청취승인본을 그대로 재사용했다.

---

## 생성 전 준비단계 기록

# 일본어 음성 배역 준비·검수 보고

판정: **WARN** · 2026-12-09T05:16:21.167909+00:00

이번 단계는 배역 준비와 기존 시범의 기술 검사다. 신규 음성 생성·유료 전사·직접 청취는 실시하지 않았다.

| 검사 | 결과 |
|---|---|
| 문장·번역·디렉션 ID | 174개 일치, 누락·중복 0 |
| 신규 배역 | 13개 실제 ID 제안, 기존3개 보존 |
| 배역 합계 | 16개, 고유voice ID16개, 직원/고객중복0 |
| 라이브러리 연결 필요 | 12개 |
| 정확한 decade 미확인/범위 근사 | 9개 |
| 성별·원어민 언어/억양 | 신규13개 모두 제공자 일본어·성별·표준/관동 억양 근거 있음 |
| 기존 일본어 MP3 | 3개 SHA·전체 디코딩·길이 PASS |
| 입력·공통config·manifest | SHA 불변 |
| 직접 청취 / ASR | 미실시 / 미실시 |
| 유료 호출 | 0 |

## 배역 제안

| 배역 | 목소리 | 나이 근거 | 연결 |
|---|---|---|---|
| customer / 남 20대 | Asahi - Japanese male | 근사·정확한 decade 확인 필요 | 계정에서 조회 가능 |
| customer / 남 30대 | Haru - Gentle & Natural Japanese Male | 범위 근사(30대 후반~40대) | 라이브러리 추가 필요 |
| customer / 남 40대 | Kai -For narration and presentations | 근사·정확한 decade 확인 필요 | 라이브러리 추가 필요 |
| customer / 남 50대 | Joh - Calm Japanese Male Narration | 제공자 decade 명시 | 라이브러리 추가 필요 |
| customer / 여 30대 | Kyon - Calm Japanese Narration | 근사·정확한 decade 확인 필요 | 라이브러리 추가 필요 |
| customer / 여 40대 | otomimi（オトミミ） | 근사·정확한 decade 확인 필요 | 라이브러리 추가 필요 |
| customer / 여 50대 | Chisa | 근사·정확한 decade 확인 필요 | 라이브러리 추가 필요 |
| staff / 남 20대 | Tomoya – Calm, Clear, Trustworthy | 제공자 decade 명시 | 라이브러리 추가 필요 |
| staff / 남 50대 | Ichiro(イチロー) - Trustworthy BusinessVoice | 제공자 decade 명시 | 라이브러리 추가 필요 |
| staff / 여 20대 | Hana - Warm, Clear and polite | 근사·정확한 decade 확인 필요 | 라이브러리 추가 필요 |
| staff / 여 30대 | Popo - Professional Calm Japanese Female Voice | 제공자 decade 명시 | 라이브러리 추가 필요 |
| staff / 여 40대 | Akemi - Friendly Japanese Guide | 근사·정확한 decade 확인 필요 | 라이브러리 추가 필요 |
| staff / 여 50대 | Naoko - Composed, Delicate & Literary | 근사·정확한 decade 확인 필요 | 라이브러리 추가 필요 |

여성40/50대 등은 middle-aged metadata에 근거한 배정 제안이며 실제40/50대임을 확인했다는 뜻이 아니다. Haru는 영문설명30s와 일문설명30대후반~40대가 함께 있어 근사 배정으로 표시했다.

## 시범 파일 검사

| 문장 | 길이 | 결과 |
|---|---:|---|
| F-012 | 4.40초 | SHA·디코딩·태그 제거 후 정답텍스트 일치 PASS |
| F-037 | 5.28초 | SHA·디코딩·태그 제거 후 정답텍스트 일치 PASS |
| P-068 | 8.24초 | SHA·디코딩·태그 제거 후 정답텍스트 일치 PASS |

## 발음·내용 검수 위험

### 영문 제품명·브랜드

P-003, P-004, P-005, P-018, P-019, P-032, P-036, P-038, P-040, P-042, P-043, P-044, P-046, P-047, P-049, P-051, P-053, P-060, P-061, P-062, P-063, P-064, P-065, P-066, P-067, P-068, P-069, P-071, P-072, P-073, P-074, P-075, P-076, P-077, P-079, P-080, P-082, P-083, P-085, P-086, P-087, P-088, P-089, P-092, P-094, P-095, P-096, P-099, P-106

일본어 문장 안의 영문을 영어식으로 읽거나 철자 낭독할 위험. 승인된 P-068은 보존하고 다른 브랜드/배역은 별도 청취 필요.

### 약어·모델·기호

F-009, P-032, P-033, P-045, P-046, P-051, P-053, P-056, P-058, P-059, P-061, P-066, P-067, P-084, P-085, P-086, P-087, P-101

FLX/CPT/SMAS/PTT/LDM/II/V/CO2/BBL/LED/RF/HB/PRP/ACR/MCT/ASCEplus와 +, α, B1의 읽는 방식 확인. 번역문·정답은 유지.

### 수치·단위·기간

F-005, F-008, F-010, F-012, F-014, F-025, F-030, F-033, F-035, F-044, F-046, P-013, P-015, P-020, P-023, P-025, P-028, P-039, P-040, P-041, P-046, P-048, P-055, P-057, P-073, P-080, P-104, P-112, P-120

ショット/単位/cc/キロジュール/パルス와 2〜3일·횟수·주수·제품 번호를 빠뜨리지 않는지 확인. 7月 등 일본어 숫자 관용 읽기도 청취 필요.

### 부정·가능 여부

F-013, F-020, F-021, F-031, F-032, F-036, F-041, F-042, F-049, F-050, P-053, P-055

시술 제한·어려움·피해야 할 행동·희망을 담은 부정/질문 어미의 누락·반전 여부 확인. 텍스트를 고치지 않음.

승인된 브랜드 시범 P-068(Elravie Re2O / Re2O Fine)은 그대로 보존한다. THE CHAEUM, ULKIN, Ultherapy PRIME, ASCEplus 등 아직 생성하지 않은 문장의 현장 발음은 이 단계에서 통과로 판정하지 않았다. 발음 보정이 필요하면 정답JSON은 건드리지 않고 코디가 tts_text용 별도규칙을 검토해야 한다.

## 문자 수·비용

- 일본어 정답문자: 6,285자.
- 태그 포함 TTS: 9,216자; 시범 163자 재사용, 신규 9,053자.
- 일본어 시범3개 요청별 history 사용량: 85크레딧.
- 관측비율 단순 적용 시 신규 약 4,720.89크레딧. Sakura의2배요율과 다른배역의1배요율이 섞인 비율이므로 확정 견적이 아니다.
- 계정 조회 잔여: 23,575크레딧(계정전체값, 언어별 예약 아님).

## 다음 단계

코디가 제안 배역의 라이브러리 연결·실제모델호환·최종요율을 확인하고 공통config에 반영한 뒤 별도 생성 지시를 내려야 한다. 생성 후에는 누락/손상/길이/목소리고정 검사를 하고, ASR을 쓸 경우 유료전사 예산을 별도 확인해야 한다. 원어민 억양·정확한 연령감·브랜드 발음의 최종청취는 여전히 필요하다.

조회 근거: ElevenLabs MCP creative_list_voices(ja), 계정 GET /v1/voices/{voice_id}, 공개 GET /v1/shared-voices, 계정 GET /v1/user/subscription. 키·비공개 응답본문은 저장하지 않았다.
