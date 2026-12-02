# qa-3 — 실물 3: dev ext 펜차트 P1 ~ P7 · 상담 시작 · 상태 조회

- 대상: dev 서버 `/api/ext`(KOS = 데모 지점 `6a793cd9…`) · 코드 dev `03262824` · 2026-12-02 16:33 ~ 16:41 KST
- 계약: DAY-SPEC-009(P1 ~ P7 · 케이스 표 · P3 검사 순서) · DAY-SPEC-008 개정 ②(ext 상담 시작 · `GET /writes/{writeId}`)
- ext 키: `~/.config/day/ext-grants-dev-20261127.local.json`(값 안 옮김). `X-Day-Client: qa-3`.
- `X-Ext-Staff-Id`: **dev 에 이미 로그인돼 있던 dev 데모 테스트 계정 직원**(`d612b357…`, 코디 OK). 새 DAY 로그인은 만들지 않음. imkrmin 은 dev DAY 로그인이 없어 쓰지 않음.
- 고객 · 예약: 데모 「테스트」 고객(`visitorId 6b0e6ad5…` · DAY `fab5fa25…`)만 씀.
  - 펜차트 = 오늘 12:00 방문 `0720c348…`(qa-2 의 귀가 방문 · KOS 일정 `0a957569…`).
  - 상담 시작 = 이번에 KOS 데모 웹에서 새로 만든 17:30 방문 `9fc99e38…`(KOS 일정 `6c7b34ba…`).
- 이미지: 합성 64×48 PNG 2장(단색 · 156바이트). 고객 사진 · 실제 서명 아님.
- KOS 확인: DAY 서버를 거치지 않고 읽기만 함. 직원 테스트 계정(imkrmin)으로 UA 끝 `(local-ref)` 를 달고 `get-visitor-images` · `get-schedule-detail` 를 불렀다. 끝나고 그 로그인은 해제.
- dev DB 읽기: `psql service=day-dev`(read only 세션) · 터널 `ssh -f -N day-db` → 끝나고 내림.
- 시간: 각 수치는 클라이언트에서 잰 요청 왕복. P7 은 1초 간격 폴링, 걸린 초는 P3 · P6 · 상담 시작을 보낸 시각부터 잼.

## 결과 요약

| # | 단계 | 요청 | 응답 | 걸린 초 | KOS 확인 | 판정 |
|---|---|---|---|---|---|---|
| 1 | P1 양식 목록 | `GET /agreement-templates` | 200 · 분류 5 · 양식 7 | 0.07 | — (DAY 표만 · 계약대로) | PASS |
| 2 | P2 양식 이미지 | `GET /agreement-templates/{e0593876…}/image` | 200 · 919,634 바이트 · `image/png` · PNG 머리 | 0.25 | — | PASS |
| 3 | P4 저장 전 | `GET /reservations/0720c348…/signed-agreements` | 200 · `signed` 0장 | 0.07 | — | 기준 |
| 4 | **P3 서명본 2장**(양식 `e0593876…` · `d8783faf…`) + `Idempotency-Key` | `POST …/signed-agreements` multipart | **202** `{writeId c1c17a7c…, status pending, signedAgreementIds [297dc5e9…, d88e7bce…]}` | 0.21 | — | PASS |
| 5 | **P7** | `GET /writes/c1c17a7c…` | pending(0.05s) → **confirmed** | **1.32s**(P3 보낸 때부터) | — | PASS |
| 6 | **P4** | `GET …/signed-agreements` | 200 · 2장(서명본 id · 양식 id 맞음 · `customerId` = 테스트 고객 · `signedAt` 같은 시각) | 0.10 | — | PASS |
| 7 | **P5** 이미지 2장 | `GET …/signed-agreements/{id}/image` | 200 · 156 바이트 · `image/png` · **sha256 = 올린 파일과 같음**(2장 모두) | 0.07 · 0.11 | — | PASS |
| 8 | **KOS 확인(저장)** | KOS `get-visitor-images {visitorId, scheduleId 0a957569…, deleted:false}` | 살아 있는 행 2개 · 둘 다 **`source=AGREEMENT`** · 파일 이름 `<고객이름>_20261202_<서명본 id 32 hex>.png`(DAY 서명본 id 와 같음) | — | **보임** | PASS |
| 9 | **P6 1장 삭제**(`297dc5e9…`) | `DELETE …/signed-agreements/297dc5e9…` | **202** `{writeId 1660449d…, status pending}` | 0.10 | — | PASS |
| 10 | P7 | `GET /writes/1660449d…` | pending → **confirmed** | **1.21s** | — | PASS |
| 11 | P4 · P5(지운 id) | | P4 = `d88e7bce…` 1장만 · P5 지운 id = 404 `signed_agreement_not_found` | | — | PASS |
| 12 | **KOS 확인(삭제 · OQ-P8)** | KOS `get-visitor-images` 살아 있는 행 · 지운 행 | 살아 있는 AGREEMENT = 1개(`…945c`) · **`…945b`(297dc5e9) 는 `deleted:true` 목록으로 옮겨감** | — | **사라짐** | **PASS — OQ-P8 삭제 칸: `delete-visitor-images` 로 AGREEMENT 행이 지워진다(데모 확인)** |
| 13 | 정리 — P6 남은 1장(`d88e7bce…`) | `DELETE …` | 202 `{writeId 09642c4c…}` → P7 confirmed | 0.55 / **1.66s** | KOS 살아 있는 AGREEMENT 0 · 둘 다 `deleted:true` | PASS |

### 실패 꼴(6번)

| 경우 | 응답 | 계약 | 판정 |
|---|---|---|---|
| P3 `X-Ext-Staff-Id` 없음 | **400** `invalid_request` 「X-Ext-Staff-Id: 입력을 확인해 주세요」 | 009 P3 표 2번 | PASS |
| P3 없는 양식 id(새 uuid) | **400** `invalid_request` 「template not found」(field `templateIds`) | 009 P3 표 **5번 = 400 `invalid_request`**(「양식 없음」) | PASS(계약대로) — 브리프에 적힌 「404 `template_not_found`」은 **P2 쪽 코드**. P3 는 400 이 맞다 |
| P2 없는 양식 id | **404** `template_not_found` | 009 P2 | PASS |
| P5 없는 id(새 uuid) | **404** `signed_agreement_not_found` | 009 P5 | PASS |
| P3 같은 `Idempotency-Key` + 같은 본문 다시 | **202** · **같은 `writeId`(c1c17a7c…)** · 같은 `signedAgreementIds` · `status confirmed`(그 쓰기의 지금 결과) · P4 그대로 2장(두 벌 없음) | 009 「P3 재시도 키」 | PASS |

실패 꼴 뒤 P4 = 2장 그대로(실패 요청은 아무것도 남기지 않음).

### ext 상담 시작 · 상태 조회(7번 · 코디 답 (a))

| # | 단계 | 결과 | 걸린 초 | 판정 |
|---|---|---|---|---|
| 1 | 준비(KOS 데모 웹 · 직원 테스트 계정 · 병원 「…DEMO」 확인). 테스트 고객 No.631 → [예약 생성하기] 오늘 17:30 「4층 / 국내」 · 상담 필요 ✓ → 저장(`reserve` 200) → [접수](`recept` 200) → 단계 [상담 대기](`change-flow-step` 200) | dev 동기화 ~18s 뒤 DAY `9fc99e38…` = `received` · `consultation_waiting` | — | 준비 |
| 2 | 실패 꼴 — 상담 대기 아닌 예약(`0720c348…` 귀가) | **409** `visit_stage_changed` 「상담 대기 상태에서 시작할 수 있어요」 · 상태 변화 없음 | 0.11 | PASS |
| 3 | 실패 꼴 — `X-Ext-Staff-Id` 없음 | **400** `invalid_request` | 0.08 | PASS |
| 4 | **상담 시작** `POST /reservations/9fc99e38…/consultation-start` | **202** `{writeId aa4c5209…, status pending}` | 0.11 | PASS |
| 5 | **상태 조회** `GET /writes/aa4c5209…` | pending(0.07s) → **confirmed** | **1.26s** | PASS |
| 6 | 같은 요청 다시 | 202 · **같은 `writeId`** · `confirmed`(「이미 시작했으면 그 쓰기를 다시 돌려준다」) | 0.12 | PASS |
| 7 | **KOS 다시 읽기**(`get-schedule-detail`) | `flowStep = CONSULTATION` · `status = IN_PROGRESS` · 단계 시각 07:38:20.615Z. KOS 웹 화면도 「상담 진행」(k11) | — | PASS |
| 8 | DAY 쪽 | `visit.flow_step = consultation`(KOS 시각과 같음) · `partner_consultation_start` 1행(partner `qa-3`) · ext 예약 상세 `state = {main: consultation, sub: doing}` · 큐 1행 `confirmed` | — | PASS |
| 9 | 정리 — KOS 웹 단계 [귀가] | KOS 「귀가됨」(k13) → dev 동기화 뒤 DAY `completed / completed` | — | 정리 |

- 관찰: KOS 웹의 단계 메뉴는 아무 단계로나 옮길 수 있다(상담 진행 → 상담 대기도 메뉴에 있음 · k09). 그래서 KOS 단계 자체는 되돌릴 수 있다. 다만 DAY 의 `partner_consultation_start` 기록은 남고, 같은 예약에 상담 시작을 다시 부르면 그 기록 때문에 같은 쓰기를 돌려준다. 이번에는 코디 지시대로 귀가로 정리했다.

## 큐 · DB 확인(dev · 읽기만)

- `external_outbox`(이번 실행 4행): 서명본 저장 `91814735…` · 삭제 2행 · 상담 시작 `9802a7d1…` 모두 `confirmed`. `pending` · `unknown` · `failed` 남은 행 없음.
- `signed_agreement`: `297dc5e9…` · `d88e7bce…` = 같은 `submission_id`(= `writeId c1c17a7c…`) · 둘 다 `deleted_at` 있음. 테스트 고객 2명의 살아 있는 서명본 = 0.

## 발견 · 주의

- **OQ-P8(삭제 칸) 데모 확인됨**: DAY P6 → 큐 `delete-visitor-images` → KOS AGREEMENT 행이 `deleted:true` 로 바뀌고 살아 있는 목록에서 빠진다. 같은 OQ 의 첫 칸(32 hex 파일 이름을 KOS 가 받는지)도 이번에 받는 것으로 보임(파일 이름 = `<고객이름>_YYYYMMDD_<32 hex>.png`). `equipment` 칸은 이번에 안 봄.
- 브리프의 「P3 없는 양식 → 404 `template_not_found`」는 계약과 다르다. 계약은 P3 = 400 `invalid_request`(검사 순서 5번), P2 = 404 `template_not_found`. 코드는 계약대로.
- 모든 쓰기가 첫 폴링 다음(~1.1s)에 `confirmed` 됨. `unknown` 경로는 이번에 나오지 않음.
- dev 예약 상세(ext `GET /reservations/{id}`)는 0.9s 로 다른 읽기(0.04 ~ 0.25s)보다 느림(참고).

## 남긴 데이터

| 어디 | 무엇 | 상태 |
|---|---|---|
| KOS 데모 | 테스트 고객 오늘 17:30 예약 1건(일정 `6c7b34ba-2dee-41af-b4b5-5ce3ed0d31ab`) | **귀가**(접수 → 상담 대기 → 상담 진행 → 귀가) |
| KOS 데모 | 그 방문의 상담 1건(KOS 웹 「받은 상담」 · 담당자 · 메모 없음) | 남음. DAY `consultation` 표에는 0행 |
| DAY dev | `partner_consultation_start` 1행(visit `9fc99e38…` · partner `qa-3`) · `event_log` · 큐 행 | 남음(설계상 지우는 길 없음) |
| KOS 데모 | AGREEMENT 고객 이미지 2장(방문 `0a957569…`) | **둘 다 삭제됨**(`deleted:true`) |
| DAY dev | `signed_agreement` 2행 | 소프트 삭제 · 살아 있는 것 0 |
| DAY dev 저장소 | 서명본 파일 2개 | 확인 못 함(저장소 직접 보지 않음 · 계약상 삭제는 행 소프트 삭제) |

새 구매 없음 · 다른 고객 없음 · prod 안 씀.

## 세션 · 정리

- imkrmin `(local-ref)` 로그인 1건(07:35Z) 해제. KOS 웹은 [로그아웃](`sign-out` 200) 하고 브라우저 닫음. 남은 활성 로그인은 00:25Z 1건뿐(다른 IP · 내 것 아님 · 손대지 않음).
- dev DAY 로그인은 새로 만들지 않음. 쓴 직원 세션(dev 데모 테스트 계정)은 원래 있던 것이라 그대로 둠.
- DB 터널(`ssh -f -N day-db`, 내가 띄운 것) 내림.
- 레포 변경 없음 · 커밋 없음. 임시 파일은 `/private/tmp/day-qa3/`(스크립트 · 합성 PNG · openapi 사본). 키 · 토큰은 파일에 남기지 않았다(KOS 토큰 임시 파일은 해제 때 지움).
- 스크린샷 `qa-3/k01 ~ k13`(KOS 데모 웹). 테스트 고객의 가짜 이메일 칸은 가림.
