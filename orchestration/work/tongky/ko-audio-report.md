# 한국어 평가 음성 생성·검수 보고

**결과: 생성 및 기술 검사 PASS, 청취·나이·일부 발음 확인 WARN.**

## 생성 결과

| 항목 | 결과 |
|---|---:|
| 전체 한국어 MP3 | 174개 |
| 기존 시범 재사용 | 3개 |
| 신규 생성 요청 | 171개 |
| 누락·없는 ID·중복 request_id | 0개 |
| 실패·요청 중 상태 | 0개 |
| 전체 디코딩·SHA·설정 검사 | 174개 통과 |
| 길이 | 1.52~10.00초 |
| 총 길이 | 857.04초 |
| 극단 길이(<0.8초 또는 >60초) | 0개 |
| 완전 무음/극저음 피크 검사 | 174개 통과 |
| 고정 배역 | 16개 |
| 직원·고객 목소리 중복 | 0개 |

한국어는 확정 디렉션 spoken_text를 사용했다. 말투·속도는 기존 설정의 오디오 태그로 전달했고, seed·모델·목소리 설정을 기록했다. 기존 시범 3개의 voice/text/settings/request fingerprint와 SHA256을 유지했다. 모든 MP3는 Git에서 제외돼 있다.

## 비용과 보존

- 입력: spoken_text 5,818자, 오디오 태그 포함 TTS 입력 8,749자.
- 신규 171개: provider request_id별 history 청구 합계 **3,784크레딧**. 171개 모두 history 사용량을 확보했다.
- 기존 한국어 시범 3개 64크레딧을 포함한 한국어 전체 사용량은 **3,848크레딧**이다.
- 배정 cap 17,182크레딧 이내다. 계정 전체 사용량 증가는 다른 언어 동시 사용을 포함하므로 한국어 비용으로 사용하지 않았다.
- data JSON 3개와 기존 시범 21개, 합계 24개 파일의 작업 전후 SHA256이 같다. 공통 voice-config와 manifest는 이 워커가 수정하지 않았다.
- 종료 시 공통 manifest의 작업 전후 해시 동일 여부: true.
- API 키를 산출물·로그에 기록하지 않았고 commit/push/플랜 변경을 하지 않았다.

## 검수 범위

| 검사 종류 | 실시 여부와 근거 |
|---|---|
| 입력·reading 정방향/역방향 대조 | 174문장 통과 |
| 파일 개수·ID·요청 fingerprint·SHA·배역 일관성 | 174개 통과 |
| ffmpeg 전체 디코딩·volumedetect 피크 | 174개 통과 |
| 제공자 metadata의 성별·한국어·나이 설명 | 16개 배역 확인, 아래 근사치 경고 |
| ASR 전사 | 미실시. 추가 과금하지 않음 |
| 워커의 직접 청취 | 미실시. 발음·억양·속도 청취 통과를 주장하지 않음 |
| 사용자의 기존 시범 청취 | 승인된 기존 기록을 유지 |

피크 검사는 완전 무음이나 매우 작은 신호를 걸러내는 검사다. 문장 누락, 브랜드 오독, 실제 나이·성별 청감, 말투와 속도가 의도대로 들리는지를 보증하지 않는다.

## 배역·발음 WARN

나이의 근사 배정은 고객 여 20대, 직원 남 40대, 직원 여 20대·50대, 고객 여 40대의 총 5칸이다. 제공자의 young/middle-aged 설명은 정확한 10년 단위 나이 검증이 아니다. 고객 여 50대의 순자 목소리는 제공자가 50대 여성·경상도 억양을 명시한다. 표준어 강제 요구는 없지만 지역 억양이 포함될 수 있다는 경고를 유지한다.

| 배역 | 목소리 | 나이 근거 |
|---|---|---|
| customer · 남 20대 | Jiseok - Calm Korean Narrator (차분한 내레이션) | 제공자 설명에 나이대 명시 |
| customer · 남 30대 | Yohan Koo - Confident authority, crafted for impact | 제공자 설명에 나이대 명시 |
| customer · 남 40대 | Sammy - Bright & Friendly Korean Male | 제공자 설명에 나이대 명시 |
| customer · 남 50대 | 이은상의중년목소리 | 제공자 설명에 나이대 명시 |
| customer · 여 20대 | JiYoung | 근사치 |
| customer · 여 30대 | Hyerim - Bright Korean Narrator | 제공자 설명에 나이대 명시 |
| customer · 여 40대 | Darae - Calm Korean | 근사치 |
| customer · 여 50대 | 순자 | 제공자 설명에 나이대 명시 |
| staff · 남 20대 | taemin | 제공자 설명에 나이대 명시 |
| staff · 남 30대 | Jin Ho — Korean male voice, 30s | 제공자 설명에 나이대 명시 |
| staff · 남 40대 | Tae-yang - Deep and Composed | 근사치 |
| staff · 남 50대 | Hyeonwoo | 제공자 설명에 나이대 명시 |
| staff · 여 20대 | Anna Kim | 근사치 |
| staff · 여 30대 | suzie - Calm Korean 차분하고 또렷한 나래이션 | 제공자 설명에 나이대 명시 |
| staff · 여 40대 | 선자 | 제공자 설명에 나이대 명시 |
| staff · 여 50대 | Hye-jin - Warm and Lyrical | 근사치 |

확정 입력에 남아 있는 다음 항목은 수정하지 않았다.
- P-051: 읽는 법 확인 필요: 클라리티 2의 숫자를 “투”로 읽는 안입니다. 현장 호칭을 확인해야 합니다.
- P-056: 읽는 법 확인 필요: CO2는 “씨오투”로 지정했습니다. 현장에서 “씨오이” 등으로 부르는지 확인해야 합니다.
- P-080: 읽는 법 확인 필요: 올리디아120·올리디아365의 숫자는 각각 “백이십”·“삼백육십오”로 지정했습니다. 제품의 현장 호칭을 확인해야 합니다.
- P-085: 읽는 법 확인 필요: 리젠ACR은 “리젠 에이씨알”로 지정했습니다. 약어를 그대로 읽는지 현장 호칭을 확인해야 합니다.
- P-087: 읽는 법 확인 필요: ASCE플러스는 “에이에스씨이 플러스”로 지정했습니다. 약어를 그대로 읽는지 현장 호칭을 확인해야 합니다.
- P-116: 원문의 “배레나룻제모”는 표기 확인이 필요합니다. 시술명 이름표에도 같은 표기가 있어 원문을 유지했습니다.

## 일시 중단과 재과금 없는 복구

코디네이터가 결제 문의를 보고 잠시 중단을 지시한 뒤, 사용자가 작업은 계속하라고 정정했다. F-029 요청 중 SIGINT로 종료돼 requesting 상태가 남았으므로 그대로 재시도하지 않았다. provider history의 dialogue에 있는 정확한 text·voice_id와 model·output_format·stability·요청 시각을 대조해 유일한 기존 요청을 확인했다. 해당 history audio를 GET으로 내려받아 3.60초·전체 디코딩·SHA를 검사하고 complete로 복구했다. 이 복구의 추가 유료 POST는 0개이며, 이미 과금된 21크레딧은 전체 비용에 한 번만 포함했다. 이후 dry-run에서 31개 재사용·143개 pending을 확인하고 남은 것만 이어 생성했다.

복구 판단 근거와 한계(seed/similarity는 provider history에 노출되지 않음)는 [복구 증거](audio-state/ko/recover-f029-evidence.json)에 보존했다. [공식 history 조회](https://elevenlabs.io/docs/api-reference/history/get)와 [기존 음성 GET](https://elevenlabs.io/docs/api-reference/history/get-audio)을 사용했다.

## 통합 산출물

- [빈 13칸의 배역 overlay](audio-state/ko/casting-ko.json)
- [신규 171개 언어별 manifest](audio-state/ko/manifest-ko.json)
- [174개 정합성 검사](audio-state/ko/validation-ko.json)
- [174개 디코딩·피크·해시 검사](audio-state/ko/audit-ko.json)
- [작업 전 입력·시범 기준선](audio-state/ko/pre-generation-baseline.json)

코디네이터는 overlay와 언어별 manifest를 전역 설정/manifest에 합칠 수 있다. 현재 전체 한국어 기술 검사는 완료됐으며, 추가 음성 생성이나 ASR 없이 이 단계에서 멈춘다.
