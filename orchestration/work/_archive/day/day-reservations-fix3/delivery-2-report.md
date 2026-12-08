# delivery-2 결과 보고 — SPEC 고침 4 · Delivery 갱신(#340 · #341 · #342 contract v2)

## 상태: done (사람 gate 대기 — 재승인 · receipt 미적용)

| 항목 | 값 |
|---|---|
| SPEC PR | **mediness#981**(draft · 머지 안 함) — head `73345010` |
| SPEC 커밋 | 고침 3 `9f2bd581` · 고침 4 `f7cc09ce`(계약 원천 = Issue 본문 첫 줄) · Delivery 갱신 `73345010`(30-work Spec Coverage · log 만) |
| baseline | fetch 한 origin/main **`92a96247`**(v1 `45a2e7e3` 뒤 nexus 커밋만 · products/day 변경 없음 — CLI 가 「바뀐 Contract = 최신 origin/main」 요구) |
| 갱신 방식 | `start-delivery` 같은 `idempotency_key` · `contract_version` 2 · `scope_delta` 사유(고침 3 · 4 요약) → `--plan` → `--apply` |
| CLI 결과 | 셋 다 `--plan` = `planned` · `review-delivery-plan`(human gate) · `--apply` = **`scope-delta-recorded`** · `execution_state: ready` · `spec_baseline_state: ready` · `.err` 비어 있음 |
| Issue 라벨 | `delivery-plan:review` · `execution-plan:ready` · `spec-baseline:ready`(셋 다 — 재승인 대기) |
| receipt | **적용 안 함**(사용자 몫 · v1 승인은 digest 가 바뀌어 stale) |
| lint | `--strict` 0 error · products/day 0줄 |
| 코드 | 수정 없음(`d855df18` 읽기만) |

**digest(v2)**

| Issue | 위험 | contract_digest | plan_digest(승인 대상) |
|---|---|---|---|
| #340 A | L3 | `sha256:13703286…93103d9` | `sha256:f4b8694eb8e40afed0f607095c3250810591a6126e6e9e19313c1dfb2a0859f5` |
| #341 B | L2 | `sha256:63a0303f…eecbb2` | `sha256:aa5530efec9caec72053b01c9c55c5c359c89cf67d67e72966641dbcc1c5b57c` |
| #342 C | L3 | `sha256:6c3cc812…daf47baa` | `sha256:78a8a2035a42728839d1d1e05df7f1f100f8a7d9cb3ad4b0d24190ce015bb2db` |

json · 생성기 = `delivery/`:
- `gen2.py` — v1 request 를 읽어 고침. 인자 = origin/main SHA · SPEC head SHA.
- `{a-book,b-board,c-detail}-request-v2.json`
- `-plan-v2.json`
- `-apply-v2.json` — scope delta
- `-apply-v2b.json` — 제목 다시 맞춤 · 아래 1
- `.err` — 모두 비어 있음

## 막힌 것 · 알아 둘 것

1. **CLI 의 scope-delta 갈래는 Issue 제목을 바꾸지 않는다**(`workflow.py` scope-delta 갈래는 contract · execution · body 만 바꾸고 `title` 은 일반 갈래에서만 바꾼다).
   - 첫 `--apply` 뒤 본문은 v2 인데 제목이 v1 그대로였다.
   - 같은 v2 request 를 다시 `--apply` 해서 CLI 일반 갈래(`execution-updated` — digest 그대로)로 제목을 맞췄다.
   - 우회 아님(같은 request 재실행 · 문서의 멱등 경로). harness 쪽에서 고칠 거리로 알려 둔다.
2. `partial: true` = Task projection 미연결이다(이번 범위 밖 · v1 과 같음).
3. Issue 본문 계약 원천 = SPEC head `f7cc09ce`. 뒤 `73345010` 은 30-work · log 만이라 계약 무관이다.
4. **B(#341)도 v2 로 올렸다**(E1 동행 후보 국적 한글 몫).
   - 후보를 만드는 곳이 `services/reservation_detail.py:297` 한 곳이라 우클릭 목록과 모달 목록이 같이 바뀐다.
   - 그래서 B 에 두고 C 는 제외 범위에 「B 몫」으로 적었다.
   - E2 「유입 경로」는 상세 화면이라 C 다.
   - B 계약이 바뀌었으니 B 도 재승인이 필요하다(L2).
5. 위험 등급은 그대로다(A L3 · B L2 · C L3). A 는 KOS `update-reservation` 새 칸(실물 근거 없음)이 더해져 L3 근거가 강해졌다.

## 바뀐 결과 계약 요약 (v1 → v2)

| Issue | 바뀐 것 |
|---|---|
| A #340 | **통역 = `visit.interpreter_language_code`**(migration 0045 · `customer` 통역 칸 없음) · 등록 처음 값 「통역 불필요」(RB-11 포함) · 통역 · 희망시술 = KOS 확인 뒤 붙임(옛 「같은 트랜잭션 · 고객 저장」 지움) · **[예약 변경] 세 칸**(창 · DAY 칸 요청 안 저장 · 옮기기 키 없음 그대로 · W4 + `desiredDischargeDateTimeUtc` · `BANNED_TOP` update 도 풂) · 008 확정 복사 = 그 방문 통역 · acceptance A8 새로 · A7 실물에 [예약 변경] 귀가희망시각(쓰기 · 비우기 · 키 없음 유지) |
| B #341 | E1 동행 후보 국적 한글 · acceptance A6 |
| C #342 | D5 SNS 한 줄(`snsInfo` · 짝 검사 400) · 통역 빠짐 · 두 칸 반반 · 「국적」 · 「통역」 줄 · 「유입 경로」 · SNS 보기 줄 · 연락처 휴대폰만 · 입력 중 = 초진 문진 줄 · 앱 JSON `reservation.interpreterLanguage` · `customer.sns` · `questionnaire.inputAt` · A5 실물에 SNS |

## BE ↔ 웹 · 앱 계약 이름 표 (v2 · SPEC 절 이름 그대로 · 이름 제안 포함)

| 무엇 | 이름 | 꼴 · 규칙 | Issue · SPEC |
|---|---|---|---|
| 통역 DB 칸 | **`visit.interpreter_language_code`** | FK → `interpreter_language.code` · NULL = 통역 불필요 · DAY 만 · KOS 안 보냄 · 기존 행 NULL · `customer` 에 통역 칸 없음 | A · 000 ⑬ 보충 2 |
| 언어 표 | `interpreter_language(code PK varchar(16), name, sort_order, created_at, updated_at)` | 시드 en 영어 · ja 일본어 · zh 중국어 · yue 광둥어 | A · 000 ⑬ |
| 희망시술 DB 칸 | `visit.desired_procedure_note` | text · NULL | A · 000 ⑬ |
| 등록 form | `discharge_at` · `desired_procedure` · `interpreter_language` | `HH:MM`(빈 = 안 보냄) · 글 · 언어 표 `code`(빈 = 통역 불필요 · 처음 값 늘 빈) | A · 007 API 「예약 등록」 |
| **예약 변경 form**(`PUT /reservations/visits/{visit_id}/schedule`) | `discharge_at` · `desired_procedure` · `interpreter_language`(창) | 등록과 같은 이름 · 검사 · **키 없음 = 그대로(옮기기)** · 빈 값 = 비움(창 — 통역 · 희망시술) · 귀가희망시각 비움 꼴 = 실물 | A · 007 API · 보충 3 W2 |
| KOS W3 | `reserve` 최상위 `desiredDischargeDateTimeUtc` | UTC ISO · 「선택」 = 키 없음 | A |
| KOS W4 | `update-reservation` 최상위 `desiredDischargeDateTimeUtc` | 안 바꿈 = 키 없음 · 키 없음 = KOS 기존 값 유지(실물 확인) | A · 007 「W4 + 귀가희망시각」 |
| 고객 정보 저장 form(`PUT /reservations/visits/{visit_id}/customer`) | `name` · `dial` · `phone` · **`sns_type`** · **`sns_id`** · `birth_date` · `gender` · `nationality` | 통역 없음 · `sns_type` 빈 = 「선택」 · 계정만 + 종류 「선택」 = 400(OQ-D87) | C · 007 API |
| KOS 고객 쓰기 | `visitor_personal` 한 행 = `profile`(name · phoneNumber · **`snsInfo{snsType, accountId}`**) + `passport` | 계정 비면 `snsInfo` 뺌(`mapper_personal.py:50-57`) | C · 000 §2.2.6 |
| 앱 통역 | **`reservation.interpreterLanguage{code, name} \| null`** | 「예약 정보」 「통역」 줄 · null = 「—」(~~`customer.interpreterLanguage`~~) | C · 007 앱 JSON 짝 보충 2 · 003 ㉖ 보충 2 |
| 앱 SNS | **`customer.sns`** | 서버 글 `{종류 이름} · {계정}` \| null(= 「미입력」) · OQ-A98 | C · 003 OQ-A98 |
| 앱 연락처 | `customer.contact` | 휴대폰만(SNS 대체 없앰) | C |
| 앱 입력 중 | **`questionnaire.inputAt`** | 서버 글 `YYYY.MM.DD HH:MM` \| null · 문진 행이 없어도 열린 요청이 있으면 `questionnaire` 를 싣고 이 칸만 채움 · 앱이 `displays[]` 로 판정 안 함 | C · 007 보충 3 W1 · Rule 20 |
| 앱 문진 시각 | `questionnaire.time` | `YYYY.MM.DD HH:MM` | C |
| 앱 귀가 · 희망시술 | `reservation.desiredDischargeAt`(`HH:MM` \| null) · `reservation.desiredProcedureNote` | 그대로 | C |
| 동행 후보 | `candidates[].nationality` | 한글 국적 이름(`nation_name` · 표 밖 = 코드) | B · 007 E1 |
| 현황판 | 웹 `columns[].past_spans[{start_min,end_min}]` · 앱 `pastSpans[{startMin,endMin}]` · `gray_spans` = 닫힘만 | 그대로(v1) | B |

## 남은 사람 gate

- **결과 계약 재승인 3건**: #340 L3 · #341 L2 · #342 L3 — 위 plan_digest. receipt 는 사용자 · 코디가 적용한다.
- **코드 고침 3**: 워크트리의 code-1 미커밋 구현은 v1 계약 기준이다(`customer.interpreter_language_code` · `customer.interpreterLanguage` · [예약 변경] 보기만 · SNS 없음). v2 대로 고쳐야 한다.
- **KOS DEMO 실물(완료 조건)**:
  - OQ-R50
  - OQ-D85 ① · ③
  - [예약 변경] `update-reservation` 귀가희망시각: 쓰기 · 비우기 · 키 없음 유지
- **SPEC PR #981 머지**: 구현이 끝난 뒤 머지한다. 머지 뒤 같은 key · contract_version 3 · 새 main SHA 로 재결속한다.
