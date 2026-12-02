# DAY 외부 연동 API 변경 안내 — 쓰기 방식 · 펜차트(동의서)

- 대상: DAY 외부 연동 API(`/api/ext`)를 부르는 연동처 개발자
- 적용 시점: **배포 일정은 따로 알립니다.** 이 문서는 바뀌는 계약만 담습니다.
- 담당: ___

---

## 1. 한눈에

| # | 무엇 | 꼴 | 해야 할 일 |
|---|---|---|---|
| 1 | `POST /api/ext/reservations`(예약 만들기) **없어짐** | **깨짐** | 예약 요청 `POST /api/ext/reservation-requests`(E1)로 옮기기 |
| 2 | 쓰기 경로에 `X-Ext-Staff-Id` **필수** · 값 = **DAY 직원 UUID** | **깨짐** | `GET /clinics/{clinicId}/staff` 의 `staffId` 를 연동처 직원과 이어 두기 |
| 3 | 쓰기 응답 = **202 `{writeId, status}`** | **깨짐** | 결과는 `GET /api/ext/writes/{writeId}` 로 확인 |
| 4 | 상담 시작 응답 꼴 바뀜(`{reservationId, startedAt}` → 202 `{writeId, status}`) | **깨짐** | 3과 같음 |
| 5 | 동의서 양식 · 서명본 조회 응답의 id 가 **모두 DAY UUID** · `syncedAt` 등 칸 빠짐 | **깨짐** | 응답 파싱 · 저장한 id 바꾸기 |
| 6 | 상담 메모 **빈 글 = 메모 비우기**(전에는 400) | 동작 바뀜 | 빈 글을 보내지 않던 우회가 있으면 정리 |
| 7 | 메모 5,000자 · 언어 64자 상한 · NUL 글자 = 400 | 새 검사 | 입력 길이 확인 |
| 8 | **새 경로** `GET /writes/{writeId}`(쓰기 결과) | 새 것 | 폴링 붙이기 |
| 9 | **새 경로** 펜차트 P2 · P3 · P5 · P6(양식 이미지 · 서명본 저장 · 서명본 이미지 · 서명본 삭제) | 새 것 | 필요하면 붙이기 |

바뀌지 않은 것: 인증(`X-Api-Key` 병원당 하나 · `X-Day-Client` 선택) · 호출 한도 · 오류 본문 모양 `{"error": {"code", "message"}}` · 예약 요청(E1 ~ E8) · 에이전시(`/agency/*`) · 수납 요청 `POST …/payment-requests` · 상담 계획 `GET` · `PUT …/checkout` · 그 밖 조회 경로의 응답 꼴.

---

## 2. 깨지는 변경

### 2.1 `POST /api/ext/reservations` 제거

| 전 | 후 |
|---|---|
| 202 · `Idempotency-Key` · 본문 `{name, email, start, memo}` → `{reservationId, customerId}` | **경로 없음**(OpenAPI 에서도 빠짐) |

- 외부 예약은 **예약 요청 스레드**로만 만듭니다 — `POST /api/ext/reservation-requests`(E1). 병원 데스크가 요청을 보고 예약을 만듭니다.
- `GET /availability` 의 `slots[].start` 는 E1 의 `start` 에 그대로 씁니다(전에는 `POST /reservations` 에 쓰던 값).

### 2.2 쓰기 경로의 `X-Ext-Staff-Id` = DAY 직원 UUID(필수)

대상 경로 = 아래 3장 「쓰기 경로」 표의 **헤더 필수** 행 전부(언어 · 오더 메모 · 상담 메모 · 상담 시작 · 서명본 저장 · 서명본 삭제).

| 항목 | 전 | 후 |
|---|---|---|
| 필수 여부 | 언어 · 메모 = 선택 · 상담 시작 = 필수 | **모두 필수** |
| 값 | 연동처 직원 감사 글자(`[A-Za-z0-9_.-]{1,64}`) | **DAY 직원 UUID** = `GET /clinics/{clinicId}/staff` 의 `staffId` |
| 쓰는 곳 | 기록용 | **그 직원 이름으로 씁니다** — 기록의 작성자 = 그 직원 |

- 그 직원 조건: 그 병원 직원 · 활성(`active: true`) · 시스템 계정 아님. 아니면 400 `staff_not_found`.
- 직원 목록의 `staffId` 는 스키마상 `null` 가능 칸이지만, 지금은 목록의 모든 직원에 값이 있습니다. 비활성(`active: false`) 직원은 쓰기에 쓸 수 없습니다.
- **그 직원이 DAY 에 로그인해 있어야 합니다.** 아니면 409 `staff_login_required` — 그 직원이 DAY 웹 · 앱에 로그인한 뒤 다시 보냅니다. 다른 직원 · 공용 계정으로 대신 보내지 않습니다.
- 조회 경로(`GET /reservations/{id}` · `POST /customers/lookup` · 서명본 조회 등)의 `X-Ext-Staff-Id` 는 **전처럼 선택 · 감사 글자**입니다.
- `POST …/payment-requests`(수납 요청) · `PUT …/checkout`(상담 계획)의 `X-Ext-Staff-Id` 도 **전 그대로**(필수 · 감사 글자 · UUID 아니어도 됨).

### 2.3 쓰기 응답 = 202 `{writeId, status}`

| 경로 | 전 응답 | 후 응답 |
|---|---|---|
| `PUT /customers/{customerId}/language` | 202 `{ok: true}` | 202 `{writeId, status}` |
| `PUT /reservations/{reservationId}/order-memo` | 202 `{ok: true}` | 202 `{writeId, status}` |
| `PUT /reservations/{reservationId}/consultation-memo` | 202 `{ok: true}` | 202 `{writeId, status}` |
| `POST /reservations/{reservationId}/consultation-start` | 200 `{reservationId, startedAt}` | 202 `{writeId, status}` |
| (새) `POST /reservations/{reservationId}/signed-agreements` | — | 202 `{writeId, status, signedAgreementIds}` |
| (새) `DELETE /reservations/{reservationId}/signed-agreements/{signedAgreementId}` | — | 202 `{writeId, status}` |

- **202 는 「받았다」입니다. 「반영됐다」가 아닙니다.** 전에는 202 `{ok: true}` 가 DAY 저장 완료를 뜻했지만, 이제는 `status` 와 `GET /writes/{writeId}` 결과가 기준입니다.
- `status` 는 4장의 네 값 중 하나입니다. 첫 응답이 곧 `confirmed` 일 수도 있습니다(그때는 폴링하지 않아도 됩니다).
- `failed` 면 **값은 바뀌지 않았습니다.**
- 상담 시작: 그 예약에 이미 상담 시작 기록이 있으면 그 쓰기(가장 최근 기록)의 `writeId` 와 지금 결과를 돌려줍니다(새 쓰기를 만들지 않음 · 그 쓰기가 `failed` 였으면 `failed` 가 돌아옴). 예약이 이미 「상담 중」이면(DAY 에서 시작함) 바로 202 `confirmed`(새 `writeId`)입니다.

### 2.4 펜차트(동의서) 조회 응답 — id 꼴

양식 · 서명본의 원장이 DAY 로 옮겨졌습니다. 조회는 DAY 가 가진 값을 바로 돌려줍니다(전에 있던 502 `kos_unavailable` 없음).

**`GET /agreement-templates`(P1)**

| 전 칸 | 후 칸 |
|---|---|
| `templates[].id` | `templates[].templateId`(DAY UUID) |
| `templates[].categoryId`(null 가능) | `templates[].categoryId`(DAY UUID · **필수**) |
| `templates[].title` · `fileName` · `order` | 그대로 |
| `templates[].categoryTitle`(null 가능) | `templates[].categoryTitle`(**필수**) |
| — | `templates[].contentType`(새 · `image/jpeg` · `image/png`) |
| `categories[].id` | `categories[].categoryId`(DAY UUID) |
| `categories[].title` · `order` | 그대로 |
| `syncedAt` | **없음** |

순서 = 분류 `order` → 양식 `order` → 이름.

**`GET /reservations/{reservationId}/signed-agreements`(P4)**

| 전 칸 | 후 칸 |
|---|---|
| `scheduleId` | `reservationId`(DAY 예약 UUID) |
| `visitorId` | `customerId`(DAY 고객 UUID) |
| `signed[].id` | `signed[].signedAgreementId`(DAY UUID) |
| — | `signed[].templateId`(새 · 서명한 양식 DAY UUID) |
| `signed[].fileName`(서명 이미지 원본 파일명) | `signed[].fileName` — **뜻 바뀜**: 이제 서명한 **양식의** `fileName` |
| `signed[].signedAt` | 그대로(저장 시각) |
| `signed[].source` | **없음** |
| `syncedAt` | **없음** |

- 저장해 둔 양식 · 서명본 id 가 있으면 **새 DAY UUID 로 바꿔야 합니다**(옛 id 와 새 id 를 잇는 표는 이 API 에 없습니다 — 필요하면 담당자에게 문의).

---

## 3. 경로별 표

공통: 인증 `X-Api-Key` · 오류 본문 `{"error": {"code": "...", "message": "..."}}` · **검사 순서 = 표의 「오류 코드」 칸 왼쪽부터**(앞에서 걸리면 뒤는 보지 않습니다). 키 · 한도 오류(401 `ext_unauthorized` · 429 `too_many_requests` · 503 `ext_unavailable`)는 모든 경로 공통이라 표에서 뺐습니다.

### 3.1 쓰기 경로

| 메서드 · 경로 | 필수 헤더 | 요청 | 성공 응답 | 오류 코드(검사 순서) |
|---|---|---|---|---|
| `PUT /customers/{customerId}/language` | `X-Ext-Staff-Id` | JSON `{language}` — 앞뒤 공백 뺌 · 64자 이하 · **빈 글 = 언어 비우기** | 202 `{writeId, status}` — 값이 지금과 같으면 바로 `confirmed` | 400 `invalid_request`(헤더 없음 · UUID 아님) → 400 `staff_not_found` → 404 `customer_not_found` → 400 `invalid_request`(본문) → 409 `reservation_not_linked` → 409 `conflict` → 409 `staff_login_required` |
| `PUT /reservations/{reservationId}/order-memo` | `X-Ext-Staff-Id` | JSON `{orderMemo}` — 5,000자 이하 · **빈 글 = 메모 비우기** | 202 `{writeId, status}` | 400 `invalid_request`(헤더) → 400 `staff_not_found` → 404 `reservation_not_found` → 400 `invalid_request`(본문) → 409 `reservation_not_linked` → 409 `conflict` → 409 `staff_login_required` |
| `PUT /reservations/{reservationId}/consultation-memo` | `X-Ext-Staff-Id` | JSON `{consultationMemo}` — 5,000자 이하 · **빈 글 = 메모 비우기** | 202 `{writeId, status}` | 오더 메모와 같음 |
| `POST /reservations/{reservationId}/consultation-start` | `X-Ext-Staff-Id` | 본문 없음 | 202 `{writeId, status}` — 시작 기록이 있으면 그 쓰기(가장 최근) · 이미 「상담 중」이면 바로 `confirmed` | 400 `invalid_request`(헤더) → 400 `staff_not_found` → 404 `reservation_not_found` → (시작 기록 있음 → 그 쓰기 202) → 409 `visit_not_today`(오늘 예약 아님) → 409 `visit_stage_changed`(상담 대기 · 상담 중이 아님) → (이미 상담 중 → 202 `confirmed`) → 409 `reservation_not_linked` → 409 `conflict` → 409 `staff_login_required` |
| `POST /reservations/{reservationId}/signed-agreements`(P3) | `X-Ext-Staff-Id` · `Idempotency-Key`(선택) | `multipart/form-data` — `files[]`(JPEG · PNG · 한 장 5MB 이하) + `templateIds[]`(P1 의 `templateId`) — **같은 순서 · 같은 개수 · 1장 이상** | 202 `{writeId, status, signedAgreementIds}` | 400 `invalid_request`(헤더) → 400 `staff_not_found` → 404 `reservation_not_found` → 413 `photo_too_large`(본문 전체 100MiB 넘음) → 400 `invalid_request`(장 0 · 개수 다름 · 없는 양식) → 413 `photo_too_large`(한 장 5MB 넘음) · 400 `photo_type` → 409 `idempotency_conflict`(같은 키 · 다른 본문 · 같은 키를 다른 예약에 씀) → 409 `reservation_not_linked` → 409 `conflict` → 409 `staff_login_required` → 409 · 503 `photo_disabled`(이미지 저장소 꺼짐 · 저장 실패) |
| `DELETE /reservations/{reservationId}/signed-agreements/{signedAgreementId}`(P6) | `X-Ext-Staff-Id` | 본문 없음 | 202 `{writeId, status}` — 반영되면 P4 에서 빠짐 | 400 `invalid_request`(헤더) → 400 `staff_not_found` → 404 `reservation_not_found` · `signed_agreement_not_found` → 409 `reservation_not_linked` → 409 `conflict` → 409 `staff_login_required` |

- **400 · 404 · 409 로 걸린 요청은 아무것도 남기지 않습니다**(쓰기 · `writeId` 없음).
- 언어의 「같은 값 = 바로 `confirmed`」는 `conflict` 검사 뒤 · `staff_login_required` 검사 앞입니다.
- P3 `Idempotency-Key`(1 ~ 128자 · 빈칸 없음): **키는 병원 안에서 한 번만 씁니다 — 저장마다 새 키(UUID 권장).** 같은 키를 다른 예약에 쓰면 409 `idempotency_conflict` 입니다(양식 id · 순번처럼 예약마다 되풀이되는 값을 키로 쓰지 마세요). 같은 키 + 같은 본문 = 처음 저장의 결과 그대로(같은 `writeId` · 같은 `signedAgreementIds` · `status` = 지금 결과) · 두 벌 저장 없음 · 처음이 `failed` 면 다시 보내도 `failed` — 새로 하려면 **새 키**. 같은 키의 앞 저장이 있으면 `reservation_not_linked` · `conflict` · `staff_login_required` 를 보지 않고 앞 결과를 돌려줍니다. 키 없음 = 요청마다 새 저장.
- P3 `signedAgreementIds` = 보낸 장 순서대로 미리 정한 서명본 id. **`confirmed` 전에는 P4 · P5 · P6 에 없습니다**(404 `signed_agreement_not_found`). 여러 장 = 한 건 — 한 장이라도 실패하면 그 저장 전부 `failed` · 서명본이 하나도 생기지 않습니다.
- P3 · P6 은 아직 반영 대기인 서명본 id 에 404 를 줍니다 — 반영 여부는 `GET /writes/{writeId}`.

### 3.2 새 경로 · 바뀐 읽기

| 메서드 · 경로 | 헤더 | 요청 | 성공 응답 | 오류 코드 |
|---|---|---|---|---|
| `GET /writes/{writeId}`(새 · P7) | — | — | 200 `{writeId, status, error}` — `error` = `failed` 일 때만 `{code, message}` · 그 밖 `null` | 404 `write_not_found`(모르는 id · 다른 병원 · UUID 아님) |
| `GET /agreement-templates`(P1 · 응답 바뀜) | — | — | 200 `{categories: [{categoryId, title, order}], templates: [{templateId, categoryId, categoryTitle, title, fileName, order, contentType}]}` — 양식이 없으면 빈 목록 | (공통만) |
| `GET /agreement-templates/{templateId}/image`(새 · P2) | — | — | 200 이미지 바이트(`image/jpeg` · `image/png`) | 404 `template_not_found` · 503 `photo_disabled`(이미지를 열 수 없음) |
| `GET /reservations/{reservationId}/signed-agreements`(P4 · 응답 바뀜) | `X-Ext-Staff-Id`(선택 · 감사) | — | 200 `{reservationId, customerId, signed: [{signedAgreementId, templateId, fileName, signedAt}]}` — 반영된 저장만 · `signedAt` 순 | 400 `invalid_request`(헤더 꼴) · 404 `reservation_not_found` |
| `GET /reservations/{reservationId}/signed-agreements/{signedAgreementId}/image`(새 · P5) | `X-Ext-Staff-Id`(선택 · 감사) | — | 200 이미지 바이트 | 400 `invalid_request`(헤더 꼴) · 404 `reservation_not_found` · `signed_agreement_not_found`(반영 대기 id 포함) · 503 `photo_disabled` |

- `GET /writes/{writeId}` 는 ext 쓰기(언어 · 메모 · 상담 시작 · 서명본 저장 · 삭제) 공통입니다.
- 그 밖 조회 경로(`/customers/visits` · `/customers/reservations` · `/reservations/{id}` · `/customers/lookup` · `/reservations/board` · `/availability` 등)는 응답 꼴이 바뀌지 않았습니다.
- **모든 ext 경로**: 경로 · 질의 · 본문에 NUL 글자(`\x00` · `%00` · `\u0000`)가 있으면 400 `invalid_request`.

---

## 4. 쓰기 결과 — `status` 네 값

| `status` | 뜻 | 연동처가 할 일 |
|---|---|---|
| `pending` | 받았고 반영 대기 중 | 계속 폴링 |
| `unknown` | 결과 확인 중(곧 `confirmed` · `failed` 로 끝남) | 계속 폴링 · **같은 요청을 다시 보내지 않기** |
| `confirmed` | 반영됨 | 끝 — 조회 경로에 새 값이 보임 |
| `failed` | 반영 안 됨 · **값은 바뀌지 않음** | 끝 — `error.code` 를 보고 5장 표대로 |

`failed` 의 `error.code`

| `error.code` | 뜻 | 다시 보내도 되나 |
|---|---|---|
| `kos_rejected` | 병원 시스템이 거절함 | 같은 값 그대로면 또 거절될 수 있음 — 값 · 대상을 확인한 뒤 |
| `staff_login_required` | 작성 직원이 DAY 에 로그인해 있지 않음(보낼 차례에 로그인이 끝남) | 그 직원이 로그인한 뒤 **새로** 보냄 |
| `blocked` | 같은 대상의 앞 쓰기가 실패해 이 쓰기도 보내지 않음 | 앞 실패를 확인한 뒤 **새로** 보냄 |
| `unknown_timeout` | 결과를 끝내 확인하지 못함 | 조회 경로로 지금 값을 먼저 확인한 뒤 판단(펜차트는 P4 에 없으면 다시 보내도 됨) |
| `unsupported` | 지원하지 않는 쓰기 | 아니오 — 담당자 문의 |

- `error.message` 는 지금 `code` 와 같은 글자입니다(사람이 읽을 설명은 위 표).
- **OpenAPI(Swagger) 설명과 다른 점** — 이 문서가 맞습니다: ① `status` 설명의 `failed` = 「같은 요청을 다시 보내세요」는 모든 `error.code` 에 맞지 않습니다(위 표대로 판단) ② P3 응답 404 설명에 `staff_not_found` 가 적혀 있지만 실제는 400 입니다.

**폴링**

| 항목 | 값 |
|---|---|
| 간격 | **1초** |
| 최대 | **180초** — 그 뒤에는 `failed(unknown_timeout)` 으로 끝남 |
| 보통 끝나는 시간 | 몇 초(DAY 는 받은 뒤 최대 6초 안에 확인을 마치려 함) |
| 멈출 때 | `confirmed` · `failed` 를 받으면 · 404 `write_not_found` 면 |

호출 한도(병원 키당 분당 10,000)는 폴링에도 셉니다.

---

## 5. 오류 코드 표

| HTTP | `code` | 뜻 | 다시 해도 되나 |
|---|---|---|---|
| 400 | `invalid_request` | 헤더(`X-Ext-Staff-Id` 없음 · UUID 아님) · 본문 · 질의가 틀림 · NUL 글자 · 길이 넘음 · 서명본 장 수 · 양식 id 틀림 | 고친 뒤 |
| 400 | `staff_not_found` | `X-Ext-Staff-Id` 가 그 병원 활성 직원이 아님 | 직원 목록의 `staffId` 로 고친 뒤 |
| 400 | `photo_type` | 서명본이 JPEG · PNG 가 아님 | 형식을 고친 뒤 |
| 413 | `photo_too_large` | 서명본 한 장이 5MB 넘음 · 본문 전체가 100MiB 넘음 | 줄인 뒤 · 나눠 보낸 뒤 |
| 404 | `customer_not_found` | 고객 없음(다른 병원 포함) | 아니오 |
| 404 | `reservation_not_found` | 예약 없음(다른 병원 포함) | 아니오 |
| 404 | `signed_agreement_not_found` | 서명본 없음 · 아직 반영 대기인 서명본 | 반영 대기면 `GET /writes/{writeId}` 가 `confirmed` 된 뒤 |
| 404 | `template_not_found` | 양식 없음 | 아니오 |
| 404 | `write_not_found` | `writeId` 를 모름(다른 병원 포함) | 아니오 |
| 409 | `reservation_not_linked` | 대상(고객 · 예약)이 병원 시스템과 연결되지 않음 | **아니오**(다시 해도 같음) — 담당자 문의 |
| 409 | `conflict` | 같은 대상(같은 예약 · 같은 고객)의 앞 쓰기가 아직 반영 대기 | **잠깐 뒤 다시** — 앞 쓰기의 `writeId` 가 끝난 뒤 |
| 409 | `staff_login_required` | 작성 직원이 DAY 에 로그인해 있지 않음 | 그 직원이 로그인한 뒤 |
| 409 | `idempotency_conflict` | 같은 `Idempotency-Key` 로 다른 본문 · 같은 키를 다른 예약에 씀 | 새 키로 |
| 409 | `visit_not_today` | 상담 시작 — 오늘 예약이 아님 | 아니오 |
| 409 | `visit_stage_changed` | 상담 시작 — 상담 대기 · 상담 중이 아님 | 아니오 |
| 409 | `photo_disabled` | 서명본 저장 — 이미지 저장소가 꺼져 있음 | 담당자 문의 |
| 503 | `photo_disabled` | 이미지를 열 수 없음 · 서명본 저장 실패 | 잠깐 뒤 |

- 이번에 새로 생긴 코드: `staff_not_found` · `reservation_not_linked` · `staff_login_required` · `write_not_found` · `signed_agreement_not_found` · `template_not_found` · (상태 조회 `error.code`) `kos_rejected` · `blocked` · `unknown_timeout` · `unsupported`.
- 409 `conflict` 는 반영 대기 하나만 뜻합니다. 같은 예약에 쓰기를 연달아 보낼 때는 **앞 쓰기가 `confirmed` · `failed` 로 끝난 뒤** 다음을 보내면 걸리지 않습니다.

---

## 6. 옮기는 법(체크리스트)

- [ ] `POST /api/ext/reservations` 호출을 지우고 예약 요청 `POST /api/ext/reservation-requests`(E1)로 옮겼다
- [ ] `GET /clinics/{clinicId}/staff` 를 불러 연동처 직원 ↔ DAY `staffId` 를 이어 두었다(`active: false` 는 쓰기에 쓰지 않음)
- [ ] 쓰기 6경로(언어 · 오더 메모 · 상담 메모 · 상담 시작 · 서명본 저장 · 서명본 삭제)에 `X-Ext-Staff-Id` = DAY 직원 UUID 를 싣는다
- [ ] 쓰기 응답 `{ok: true}` · `{reservationId, startedAt}` 파싱을 `{writeId, status}` 로 바꿨다
- [ ] `status` 가 `pending` · `unknown` 이면 `GET /writes/{writeId}` 를 1초 간격 · 최대 180초 폴링하고, `confirmed` · `failed` 에서 멈춘다
- [ ] `failed` 면 「값이 바뀌지 않음」으로 처리하고 `error.code` 별 안내를 붙였다
- [ ] 409 `staff_login_required` 를 받으면 「그 직원이 DAY 에 로그인해야 함」을 사용자에게 알린다
- [ ] 409 `conflict` 를 받으면 앞 쓰기가 끝난 뒤 다시 보낸다(같은 예약 쓰기를 동시에 보내지 않는다)
- [ ] 상담 메모 빈 글 = 비우기가 됐다 — 빈 글을 의도치 않게 보내는 곳이 없는지 봤다
- [ ] 메모 5,000자 · 언어 64자 상한을 넘지 않는다
- [ ] 동의서 조회(P1 · P4) 파싱을 새 칸 이름으로 바꾸고, 저장해 둔 옛 id 를 새 DAY UUID 로 옮겼다
- [ ] `syncedAt` · `source` · `scheduleId` · `visitorId` 를 쓰던 곳을 정리했다
- [ ] (펜차트를 붙이면) P1 → P2 → 서명 → P3(`Idempotency-Key` = 저장마다 새 UUID 권장) → P7 폴링 → P4 · P5 순서로 붙였다

## 7. 문의

- 담당: ___
- 연락처: ___
- OpenAPI(Swagger): `GET /api/ext/docs`(문서용 로그인 필요 — 기존과 같음)
