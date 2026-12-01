# be-probe-1 결과 보고 — KOS 데모 지점 실물 확인 1 (피드백 18건 중 KOS 답이 필요한 13건)

## 상태: done (13건 중 12건 확인 · 6-R1 은 「데모 지점에서 보이는 양식 하나뿐」까지만)

- 실행: 2026-11-30 16:20 ~ 17:00 KST · 코드 ref = 워크트리 `kknaksss/day-reservations-fix2` = `origin/dev` `7ed17b67`
- 호출은 전부 DAY `KosClient`(`backend/day/emr/kos/client.py` `internal()` · `open()`) 그대로다. 새 HTTP 코드는 없다. 오류 본문을 보려고 응답을 그대로 통과시키며 마지막 본문을 메모리에 남기는 transport 만 끼웠다(`pcommon.Recorder`).
- 본문은 DAY 가 지금 보내는 모양이다.
  - `writes.plan_reservation`(CreateCustomer · Reserve) · `add_room_assign` · `ROOM` · `ORDER_MEMO` · `FLOW_STEP` · `ASSIGNEES` · `COMPLETE` · `CANCEL`
  - 시술권 작업 = `emr/kos/ticket_tasks.pick_ticket_tasks`
  - 문진 = `/q` `answersBody()`(`day.js:9225-9246`) 모양 + `visitorId`
  - 수납 = `demo/kos_board.Seeder._purchase_item` · 같은 5단계
- 데모 지점 확인(`check_demo_tenant` + `check_open_key_is_demo` 같은 확인)은 **스크립트마다 매번 통과한 뒤에만** 썼다. sign-in 기기 한도에 걸린 적은 없다.
- 레포 파일 수정 · 커밋 없음(`git status` 깨끗). 값 · 토큰 · 개인정보 원문은 출력하지 않았다. 아래는 키 이름 · 모양 · O / X · id 앞 8자만이다. 문진 양식의 쪽 · 질문 · 선택지 제목은 병원 양식 글자라 그대로 적었다.
- 스크립트 · 기록: `/private/tmp/day-probe-fix2/`(`log.md` 단계별 모양 기록 · `state.json` 고른 id · 직원 이름과 시험 번호는 지움)

## 맨 위 표

| # | 경로(끝 이름) | 응답 | O / X | 비고 · 걸린 초(응답) |
|---|---|---|---|---|
| 3-R1 | 내부 `reservation/v2/commands/reserve` 같은 고객 · 같은 시각(12-03 11:00-11:30) · 같은 그룹 두 번째 | **400** | 거절 O · 개인정보 X | 본문 `{status, message, className, properties[], errorProperties[{key, reason}]}`. `message` = `className` = `"InvalidRequestException"`. `errorProperties = [{key:"startDateTime", reason:"NotAvailable"}]`. 본문 184자에 이름 · 번호 **없음**. 0.04초 |
| 3-R2 | 같은 `reserve` — 다른 그룹 · 부분 겹침 · 같은 시작 다른 길이 · 인접 | 아래 줄별 | — | **시작 · 끝이 모두 같을 때만 거절**로 보인다. 부분 겹침은 모두 받는다 |
| 3-R2a | 다른 30분 그룹 · 같은 11:00-11:30 | 400 | 거절 O | 3-R1 과 같은 본문(`startDateTime NotAvailable`) |
| 3-R2b | 15분 그룹 11:15-11:30(안쪽 겹침 · 끝 같음) | 200 | 받음 | 다시 읽기 O(RESERVED · 시간 · 그룹) |
| 3-R2c | 60분 그룹 10:30-11:30(앞쪽 겹침 · 끝 같음) | 200 | 받음 | 다시 읽기 O |
| 3-R2d | 다른 30분 그룹 11:15-11:45(엇갈린 겹침) | 200 | 받음 | 다시 읽기 O |
| 3-R2e | 60분 그룹 11:00-12:00(**같은 시작** · 끝 다름) | 200 | 받음 | 정리 단계에서 확인 |
| 3-R2f | 기본 그룹 11:30-12:00(맞닿음) | 200 | 받음 | |
| 3-R2g | 11:00 예약을 취소한 뒤 같은 11:00-11:30 다시 | 200 | 받음 | **취소된 예약은 막지 않음** |
| 4-R1a | 공개 `submit-visitor-questionnaire` `countryCode "82"` | 200 | O | 응답 `{questionnaireId}` · 0.05초 |
| 4-R1b | 같음 `countryCode "+82"` | 200 | O(받음) | **고객 정보 `phoneNumber.countryCode` 가 `"+82"` 로 바뀜**(`get-visitor` 다시 읽기). 다음 `"82"` 제출로 되돌아옴 |
| 4-R1c | 같음 `countryCode ""`(번호 있음) | **500** | X | `{status:500, message:"Unknown Internal Service", className:"RuntimeException", properties:[], errorProperties:[]}` · 개인정보 없음 · 고객 정보 안 바뀜 · 0.03초 |
| 5-R1 | 공개 `get-visitor-questionnaire` 읽기 | 200 | — | `>>` = **쪽 제목 4개에만**(질문 · 선택지에는 없음). 번역 `translsMap.title.translation` 의 6개 언어에도 모두 있음 |
| 5-R2 | 공개 `submit-visitor-questionnaire` — `isSubText=false`(카카오톡 · 왓츠앱)와 `true`(라인)에 `subText` | 200 | **저장 O** | 다시 읽기(내부 `get-questionnaire-submit/legacy`)의 답 `memo` = 보낸 글자(셋 다 O). 고객 B 첫 제출로 확인 |
| 5-R3 | 양식 읽기 | — | — | 「없음」이 있는 복수(CHECK_BOX) 질문 6개: `7` · `11` · `12` · `13` · `14` · `17` |
| 6-R1 | 양식 읽기(한국 · 대만 시험 고객) | — | 하나뿐 | 두 고객의 `pages` 가 글자까지 같다. 공개 API 에는 양식 목록이 없다(양식 조회 인자는 `visitorId` 하나). 다른 병원은 금지 범위라 보지 않음 |
| 8-R1 | `add-flow-tasks`(방배정) · `add-flow-tasks`(시술권) · `change-tasks-room [1,2]` · `change-order-memo` · `change-flow-step PROCEDURE_WAITING` **동시**(오늘 P · S) | P: 200 · 200 · **400** · 200 · **400** / S: 전부 200 | 경쟁에 달림 | 순서가 바뀌면 거절하는 쌍이 **둘**: ① 단계 `PROCEDURE_WAITING` 은 시술 작업이 없으면 400 `procedures NotFound` ② 방 지정은 그 작업이 생기기 전이면 400(P). 응답은 각 0.09 ~ 0.16초 |
| 8-R2 | `PROCEDURE_WAITING` 2xx 직후 `change-tasks-assignees`(시스템 계정) → `change-tasks-complete true`(방배정 seq) | 200 · 200 | O | T(18:30 · 순서대로): 0.61초 뒤 상세에서 DONE · 담당자 = 시스템 계정 O · 단계 `PROCEDURE_WAITING` 그대로. P(단계 400 · 방 없음)에서도 200 · 0.18초 → **방 없는 방배정도 완료됨** |
| 8-R3 | `cancel-flow-tasks {reason:CANCEL}` 직후 `get-schedule-detail` | 200 | O(0.44초) | 2xx 바로 다음 첫 읽기는 아직 `NOT_STARTED`. 0.25초 간격으로 읽어 **0.44초에 `CANCELED`** |
| 10-R1 | 시술 진행 중 작업 취소 → `get-ticket-bundles` → `COMPLETED` | 200 · 200 | O | 시술권 `f4efb3ac` IN_USE → **AVAILABLE**(0.13초 · 첫 읽기). 작업의 `round {total:5, current:1}` 은 그대로 남음 |
| 10-R2 | 같은 날 새 예약 R → DAY `pick_ticket_tasks` → `add-flow-tasks` | 200 | O | DAY 가 **같은 시술권 id `f4efb3ac`** 를 고르고 KOS 가 받음(IN_USE). 회차 `round {total:5, current:1}` |
| 15-R1 | 상세 `tasks[].procedureConfiguration.productOptionConfiguration` | — | 키 O · 값 **빈 글자** | `productTitle` 키는 있지만 `""`(KOS 가 채우지 않음). DAY 시술권 작업 본문에 `productTitle` 이 없다. 묶음 `optionConfiguration.productTitle` 에는 값이 있다(9자) |

## 건별 결론

### 3-R1 · 3-R2 예약 겹침

- 400 본문 키 = `status`(int) · `message` · `className` · `properties`(빈 배열) · `errorProperties[{key, reason}]`.
  - `message` 는 사람이 읽는 글이 아니라 `className` 과 같은 `"InvalidRequestException"` 이다.
  - 뜻이 있는 칸은 `errorProperties` 하나다(`startDateTime` / `NotAvailable`).
  - **이름 · 번호 · id 가 본문에 없다**(이번 3건 모두 X).
- KOS 가 막는 범위: 같은 고객의 **시작 · 끝이 모두 같은** 예약뿐인 것으로 보인다(그룹과 관계없음).
  - 받음: 같은 시작 · 다른 끝(60분) · 같은 끝 · 다른 시작(15분 · 60분) · 엇갈림(11:15-11:45) · 맞닿음
  - `errorProperties.key` 가 `startDateTime` 이어서 「같은 시작」만 막는 것처럼 보이지만, 같은 시작이어도 길이가 다르면 받았다.
- 취소된 예약은 같은 칸 예약을 막지 않는다.
- 따라서 **부분 겹침을 막으려면 DAY 가 막는 수밖에 없다.** 같은 범위의 두 번째는 KOS 가 400 으로 막는다(DAY 가 먼저 막지 않으면 지금처럼 outbox `failed`).
- 400 본문 `errorProperties` 를 남겨도 개인정보는 실리지 않는다(이번 경우). 단 다른 KOS 오류의 본문까지 같다고는 확인하지 않았다.

### 4-R1 문진 국가번호

- `"82"` · `"+82"` 는 200, `""`(번호 있음)는 **500 `RuntimeException`** 이다 → OQ-D51 · OQ-D50 의 500 원인 후보가 **실물로 맞다**.
  - DAY `crm_error_of` 로 남기면 `KosError:500:RuntimeException`
- ⚠ 문진 제출은 고객 정보도 고친다. `"+82"` 로 낸 뒤 `get-visitor` 의 `phoneNumber.countryCode` 가 `"+82"` 가 됐다.
  - 기호가 든 국가번호가 KOS 고객 정보로 들어간다.
  - 1판에서 `create-visitor` 는 `"+82"` 를 400 으로 거부했는데(be-probe-1 §2), 문진 제출은 받아서 저장한다.
- 저장된 문진 기록 쪽의 국가번호 값은 아래 ⚠ 때문에 다시 읽지 못했다(고객 정보 쪽만 확인).
- ⚠ **문진 읽기가 첫 제출을 돌려준다.** 내부 `get-questionnaire-submit/legacy` · 공개 `get-questionnaire-submit` 모두 같았다.
  - 고객 A 로 3번 제출(200)했는데 두 경로 모두 처음 것(`6b0d2380` · 같은 `createdDateTimeUtc`)만 돌려줬다.
  - DAY `identity.read_questionnaire` 독스트링 「받은 한 건 = 마지막(OQ-D46 ③)」과 다르다.
  - 응답의 `questionnaireId` 와 하나씩 대조하지는 않았다(id 를 남기지 않음 — 확인 안 됨의 여지).
  - 공개 경로 응답은 openapi 와 달리 `data` 로 감싸지 않고 바로 온다.

### 5-R1 `>>` 실제 글자 · 번역 칸

- 쪽 4개(쪽 id `"2"` ~ `"5"`) 제목 꼴은 `「<쪽 이름> >> <설명>」`이다. `>>` 앞뒤에 빈칸 하나씩이고, 설명에 `\n` 이 들어간 쪽이 2개 있다.
  - `연락 및 방문 정보 >> 예약 확인과 진료 안내 연락에 사용돼요.`
  - `시술 정보 >> 원하시는 시술과 예산, 과거 시술 경험을 알려주세요.\n고객님께 맞는 상담을 준비하는 데 도움이 돼요.`
  - `건강 정보 >> 안전한 시술을 위해 건강 상태를 자세히 알려주세요.\n부작용과 금기 사항을 확인하는 데 사용돼요.`
  - `추가 정보 >> 원활한 상담을 위해 사용 가능한 언어와 통역 필요 여부를 알려주세요.`
- 번역 = 쪽 `translsMap.title.translation.{ko, ja, zh-Hans, zh-Hant, en, id}`. 6개 언어 모두 같은 `" >> "` 꼴이다(예: en `Contact & Visit Details >> Used for …`).
- 질문 · 선택지 제목과 그 번역(`translsMap.title` · 선택지 `translsMap.subText`)에는 `>>` 가 **없다**.
- 쪽 키 `{id, questions, title, translsMap}` · 질문 키 `{answers, questionId, sequence, title, translsMap}` · 선택지 키 `{answerId, inputType, isSubText, subText, title, translsMap}`
- 번역 언어 키가 `zh-Hans` · `zh-Hant` · `id` 다. DAY `/q` 언어 코드와 맞는지는 이번 범위 밖이다(확인 안 함).

### 5-R2 `isSubText=false` 선택지에 `subText`

- KOS 가 **받고 저장한다**. 다시 읽기 답의 `memo` = 보낸 `subText` 였다(카카오톡 · 왓츠앱 = `isSubText=false`, 라인 = `true`, 셋 다 O).
  - openapi `SelectedAnswer.subText` 도 「`INPUT_BOX` 가 아니면 설문 응답의 memo 로 저장」이다.
- 이 양식의 메신저 질문(`7` 「사용 중인 메신저 (복수 선택 가능)」) 선택지 `isSubText`:
  - 없음 `2` = false · 카카오톡 `3` = false · 라인 `4` = **true**(「라인 ID를 기재해주세요」) · 위챗 `5` = **true** · 왓츠앱 `6` = false

### 5-R3 「없음」이 있는 복수 선택 질문(전부 CHECK_BOX)

| 질문 id | 제목 | 「없음」 선택지 id |
|---|---|---|
| `7` | 사용 중인 메신저 (복수 선택 가능) | `2` |
| `11` | 과거 시술력 (복수 선택 가능) | `20` |
| `12` | 질환 | `25` |
| `13` | 복용 약물 | `34` |
| `14` | 알레르기 | `42` |
| `17` | 신체 내 금속장치 | `52` |

- 「없음」이 없는 복수 질문: `9` 원하시는 시술 · `19` 사용 가능한 언어
- 단일(SELECT_BOX): `8` · `10` · `15` · `16` · `18` · `20` · INPUT_BOX 하나짜리: `6` 이메일
- 「없음」은 모두 각 질문의 **첫 선택지**이고 `title` 이 정확히 `"없음"`(`isSubText=false`)이다.
- 덤: `17` 의 「기타」(`57`)만 `isSubText=false` 다. 다른 질문의 「기타」는 모두 `true` 다.

### 6-R1 질문 id 체계

- 데모 지점에서는 양식이 **하나뿐**으로 보인다. 한국 · 대만 시험 고객의 `pages` 가 완전히 같다.
- 공개 API 에 양식 목록 경로가 없다(openapi 확인 · 양식 조회 인자는 `visitorId` 하나).
- id 는 양식 안 일련번호 글자다: 쪽 `"2"` ~ `"5"` · 질문 `"6"` ~ `"20"` · 선택지 `"1"` ~ `"70"`. dev 표본의 `7` · `17` 과 같다.
- 다른 병원 양식의 id 체계는 **확인 안 됨**(다른 병원 키 금지).

### 8-R1 동시 묶음

- 오늘 P(17:00)와 S(18:00)에서 다섯 쓰기를 같은 순간에 보냈다(`asyncio.gather` · 하나의 `KosClient`).
  - P: 작업 2개 · 오더 메모 = 200, 방 지정 · 단계 = **400**
    - 최종: `RECEPTION` 그대로 · 메모 O · 작업 둘 다 방 없음
    - 400 본문은 동시라 못 잡았다. 같은 상태에서 단계만 다시 보내니 200 이었다.
  - S: 다섯 모두 200 · 최종 `PROCEDURE_WAITING` · 메모 O · 작업 둘 다 방 O(READY)
- 순서를 일부러 뒤집은 R(17:30 · 앞 응답 0.8초 기다림)에서 찾은 쌍:
  - ① 시술 작업이 없을 때 `PROCEDURE_WAITING` → **400 `errorProperties [{key:"procedures", reason:"NotFound"}]`**(be-probe-3 의 「방 배정 없이도 됨」은 시술 작업이 있을 때였다)
  - ② 작업이 하나도 없을 때 `change-tasks-room [1]` → **200**. 오류 없이 받았고 효과가 있었는지는 못 가렸다(뒤에 다시 지정함)
  - 오더 메모 · 작업 추가 · 방배정 추가는 순서와 관계없이 200
- 결론: **단계 `PROCEDURE_WAITING` 은 시술 작업 추가 2xx 뒤에** 보내야 한다. 방 지정은 그 작업(순번)이 생긴 뒤에 보내야 한다. 동시에 보내면 결과가 경쟁에 달린다(P 실패 · S 성공).
  - 오더 메모 · 방배정 작업 추가는 앞 결과를 기다리지 않아도 됐다.
- 방 지정이 작업 없는 순번에 400(P) / 200(R) 으로 갈린 까닭은 **확인 안 됨**이다. P 는 순번 `[1,2]` 중 일부만 있었을 수 있다.

### 8-R2 단계 직후 방 배정 자동 완료

- T(18:30): 방배정 · 시술권 작업 추가 → 방 지정 `[1,2]` → `PROCEDURE_WAITING` 200 순서로 보냈다. 그 2xx 직후 사본 반영을 기다리지 않고 `change-tasks-assignees {assigneeIds:[시스템 계정]}` → `change-tasks-complete {complete:true}` 를 보냈다.
  - 둘 다 200 · **0.61초 뒤 상세에서 DONE** · 담당자 = 시스템 계정 · 단계 `PROCEDURE_WAITING` 그대로
  - 시술 작업은 READY 그대로다
- P(동시 묶음에서 단계 · 방 지정 400 · 단계 `RECEPTION`)에서도 같은 두 쓰기가 200 · 0.18초에 DONE 이었다.
  - **방 없는 방배정 작업도 완료된다.**
  - KOS 는 방배정 완료를 단계와 묶지 않는다.
- 시스템 토큰 그대로다(`KosClient.internal`).

### 8-R3 작업 취소 직후 상세

- `cancel-flow-tasks` 2xx 바로 다음 첫 읽기는 `NOT_STARTED` 였다. **0.44초 뒤 `CANCELED`** 가 보였다.
- 그러므로 KOS 반영 지연은 1초 안이다. dev 의 「귀가 작업 취소 confirmed +5.5 ~ 8.8초」는 KOS 지연만으로는 설명되지 않는다(DAY 확인 회차 · 간격 쪽 — 확인 안 됨).

### 10-R1 시술 중 귀가 → 시술권

- `PROCEDURE` 단계에서 시술권 작업을 `CANCEL` 하면 시술권 `f4efb3ac` 가 IN_USE → **AVAILABLE** 로 바로(0.13초 · 첫 읽기) 돌아간다. 이어 `COMPLETED` 200 · `reservation.status=COMPLETED` 다(be-probe-3 ⓒ 와 같음).
- 회차 칸은 시술권(ticket)에 없다(`id · status · price · createdDateTimeUtc`). 취소된 작업의 `round {total:5, current:1}` 은 상세에 그대로 남는다.

### 10-R2 같은 시술권 다시 쓰기

- 같은 날 새 예약 R 에서 DAY `pick_ticket_tasks`(목록 순 첫 `AVAILABLE`)가 **P 에서 취소된 그 시술권 `f4efb3ac`** 를 골랐고 KOS 가 200 으로 받았다(IN_USE).
  - 회차 = `used(IN_USE · USED 수 0) + 1` = `1/5`
- S 에서도 같은 id 를 다시 골랐다(R 취소 뒤).
- 따라서 「취소된 작업의 시술권을 다음 방문이 같은 id 로 다시 쓰는 것」은 KOS 정상 동작이다. 같은 시술권 id 가 여러 방문의 작업(취소 + 살아 있음)에 걸린다.

### 15-R1 `productTitle`

- 상세 작업 경로 `tasks[].procedureConfiguration.productOptionConfiguration.productTitle` — **키는 있고 값이 `""`** 다.
  - 그 칸의 키: `medicineAndMachines · optionId · optionTitle · procedure · productTitle · translsMap · unit`. `productTitle` · `medicineAndMachines` 는 보내지 않았는데 KOS 가 채운 키다.
- 원인: DAY 시술권 작업 본문(`ticket_tasks.procedure_task_body`)에 `productTitle` 이 없다. KOS 는 보낸 옵션 칸을 저장할 뿐 상품 이름을 채우지 않는다(`optionTitle` 은 보낸 값 = 묶음 값 O).
- 값이 있는 곳: `get-ticket-bundles` 묶음 `optionConfiguration.productTitle`(9자 · 키 `optionId · optionTitle · productTitle · promotionConfiguration · translsMap`)
- DAY 읽기 경로 대조:
  - `visit_task.product_title` 을 채우는 곳은 `emr/kos/mapper_kos_keys.py:339` `task_extra` 다. 경로 `procedureConfiguration.productOptionConfiguration.productTitle` 이 KOS 와 **같다**. 값이 `""` 라 `text()` 가 None.
  - research-1 이 든 `mapper.py:347 · 361` 은 `reservation.requestedProcedures[]`(`ticketConfiguration.productTitle` · `optionConfiguration.productTitle`) 쪽이라 시술 작업 칸이 아니다.
- `productTitle` 을 실어 보내면 KOS 가 저장하는지는 **확인 안 됨**이다(지시 §1 「본문 = DAY 가 지금 보내는 것 · 칸을 지어내지 마라」로 보내지 않음).

## SPEC · 코드에 넣을 때 필요한 것 (후보 · 결정 아님)

| 건 | 후보 |
|---|---|
| 3-a | `last_error` 에 `errorProperties[].key:reason` 만 덧붙이는 것이 가능하다(이번 400 본문에 개인정보 없음 · 예: `HTTP 400 InvalidRequestException startDateTime:NotAvailable`). `_error_of`(`client.py:155`)는 모든 KOS 호출 공통이라, 다른 오류 본문에 값이 실릴 수 있는지는 따로 확인해야 한다 |
| 3-b | DAY 겹침 판정 = 같은 고객 ∧ 시간 겹침(부분 포함) ∧ 열린 예약. KOS 는 시작 · 끝이 모두 같을 때만 막고, 그룹 · 취소 예약은 따지지 않는다 → 부분 겹침 · 다른 그룹은 DAY 막기만이 유일 |
| 4-c | 번호가 있는데 국가번호가 비면 KOS 500 → DAY 가 보내기 전에 막기(화면 필수 · 서버 400 후보). `+` 등 기호는 KOS 가 받지만 **고객 정보에 그대로 저장**된다 → 숫자만 보내기 |
| 4 · 고침 8 | 문진 읽기 두 경로가 첫 제출을 돌려준다 → 「받은 한 건 = 마지막」 전제(OQ-D46 ③)를 다시 볼 것. 다시 제출한 고객의 최신 답은 KOS 읽기로 못 받는다(DAY `questionnaire_history` 가 원천) |
| 5-a · 5-b | 메신저 아이디 칸을 띄울 때 KOS 의 `isSubText` 에 기대면 카카오톡 · 왓츠앱이 빠진다. 보내면 KOS `memo` 로 저장되므로 「KOS 답 `subText`」 저장 경로는 된다. 판정 기준(질문 id `7` · 선택지 글자 · 선택지 id `3` · `6`)은 사용자 결정 |
| 5-c | `>>` 자르기는 **쪽 제목(+ 그 번역)만**으로 충분하다(질문 · 선택지에 없음). 꼴 = `" >> "` 앞부분 = 쪽 이름 · 뒷부분 = 설명(`\n` 포함) |
| 5-d | 「없음」 = 각 복수 질문의 첫 선택지 · `title == "없음"`(원문) · 이 양식 6개 질문. 선택지 id 로 가르면 양식마다 다를 수 있다(6-R1 다른 병원 확인 안 됨) |
| 8-a | 앞 결과를 꼭 기다려야 하는 것: 시술권 작업 추가 → `PROCEDURE_WAITING`(400 `procedures NotFound`) · 작업 추가 → 그 작업 방 지정. 안 기다려도 된 것: 오더 메모 · 방배정 작업 추가(서로 · 단계와) |
| 8-c | 방배정 자동 완료(`assignees` → `complete`)는 단계 2xx 직후 바로 보내도 200 · 0.2초 안 반영. 방 없는 방배정도 완료된다 |
| 8-d | 작업 취소 반영은 KOS 쪽 0.5초 안. 귀가 지연은 DAY 확인 흐름(`reservation_confirm` 간격 · 다음 일정 회차) 쪽에서 볼 것 |
| 10-a · 10-b | 작업 취소 확인 즉시 시술권이 AVAILABLE 이므로 「확인 즉시 그 고객 시술권 다시 읽기」가 맞다(다음 판매 회차를 기다릴 필요 없음) |
| 15-b | 묶음 머리 스냅샷은 `option_title` 로 된다(`optionTitle` = 묶음 값 O). `product_title` 이 필요하면 ⓐ 작업 본문에 묶음 `optionConfiguration.productTitle` 을 싣거나(KOS 가 저장하는지 실물 확인 필요) ⓑ 묶음에서 읽는다 |

## 만든 시험 데이터 (KOS id 앞 8자 · 닫은 상태)

| 무엇 | id | 상태 |
|---|---|---|
| 시험 고객 A 「남궁하나(시험)」 · KR · 가짜 번호 | `6b0d233a` | 남겨 둠. 문진 제출 3건(200) + 500 1건 |
| 시험 고객 B 「남궁두나(시험)」 · TW · 가짜 번호 | `6b0d233a`(A 와 앞 8자 같음 · 다른 id) | 남겨 둠. 문진 제출 1건 |
| 앞날 예약 12-03(3-R1 · 3-R2 · 정리 덤) | `dddbfd3e` · `de19094f` · `9c11ae65` · `5602d5d4` · `93d4270a` · `572d65ae` · `ee293a64` | 7건 모두 **CANCELED**(공개 `cancel-reservation CANCELED`) |
| 오늘 예약 P 17:00 | `a756aff7` | **COMPLETED**(작업 전부 DONE / CANCELED) |
| 오늘 예약 R 17:30 | `247dc9c1` | **COMPLETED**(작업 CANCELED) |
| 오늘 예약 S 18:00 | `2be86bfc` | **COMPLETED**(작업 CANCELED) |
| 오늘 예약 T 18:30(8-R2 순서대로) | `820a2ff4` | **COMPLETED**(방배정 DONE · 시술권 작업 CANCELED) |
| 수납(P) — 옵션 `6a8d94af` SINGLE `count=5` · 현금 | purchase `2b6ea898` · 묶음 `a8cb478a` | 승인. 시술권 5장(`f4efb3ac` · `0901ae1d` · `ce276ae8` · `4f16eeaf` · `83a4cf4c`) **모두 AVAILABLE** 로 남김(지시대로 그대로 둠) |

- 기존 데모 고객 · 예약(「YIM KIM LING SILVIA」 · 「윤승현」 포함)은 읽지도 고치지도 않았다.

## 규칙 · 주의

- ⚠ 다회 옵션 가격 나누기는 지어낸 값이다. 옵션 `price` 에 `amount` · `additional` 만 있어 be-probe-3 ⓐ-1 과 같이 `supplied = round(amount/1.1)` · `vat = 나머지` 로 보냈다. 5단계 모두 200.
- 8-R1 P 의 동시 400 두 건은 본문을 못 잡았다(전송기가 마지막 본문 하나만 남김). 같은 상태에서 단계를 혼자 다시 보내니 200 이었다. S 에서는 요청별 본문을 남기도록 고쳐 다시 돌렸으나 전부 200 이었다.
- 3-R2 「같은 시작 · 다른 끝 = 받음」은 60분 그룹 한 건으로 본 것이다(15분 같은 시작 11:00-11:15 는 안 해 봄).
- `uv run` 은 워크트리의 기존 `.venv`(gitignore 대상)를 썼다.
