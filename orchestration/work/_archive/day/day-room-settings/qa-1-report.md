# day-room-settings (Delivery #335 A6) QA — 설정 「시술실 관리」 로컬 e2e · KOS 데모 지점 실물

- 대상: 워크트리 `CENTURION_DAY/day-room-settings`(미커밋 구현) · 로컬 `http://127.0.0.1:11240`(`--kos-demo` · scheduler) · migration `0041_room_type`
- KOS: 데모 테넌트(병원 「… DEMO」 — 실 명동점 아님 · URL 테넌트 = `DAY_SEED_KOS_TENANT_ID` 일치 확인)
- 도구: 헤드리스 Playwright 1.56.1(Chromium · 1440×900 · ko-KR · scratchpad) · DB 근거 = 로컬 DB `day_dev` SELECT 만(read-only 세션)
- 기준: DAY-SPEC-010 · 시안 `settings-rooms-v4.html`(장면 PNG `design/settings-rooms-v4-S*.png`) · `be-1-report.md` · `fe-1-report.md`
- 로그인 직원 직무(KOS): **관리자**
- 레포 파일 수정 · 커밋 · 스택 조작 · DB 쓰기 없음

## 0. 진행 중 막힘 · 처리

| 막힘 | 처리 |
|---|---|
| DAY 로그인 = KOS 동시 로그인 5대 한도 | 코디 승인 → 가장 오래된 기기(695분 전) 끊음 |
| 로컬 DB hospital · staff · zone 0행 → 「DAY 에 연결된 병원이 없는 계정입니다」 | 코디가 데모 연결 시드 + 첫 동기화 → 재개 |
| KOS 웹 로그인도 5대 한도 | 같은 원칙(가장 오래된 기기 · 52.231.77.47 「8시간 전」)을 끊음 — DAY 세션(우리 IP)은 건드리지 않음 |
| 끝 | **KOS 웹 로그아웃(→ /auth/sign-in) · DAY 로그아웃(POST /logout 204 → /login?reason=logged_out)** 완료 · 저장한 세션 파일 삭제 |

## 1. 판정표

| # | 시나리오 | 판정 | 근거 |
|---|---|---|---|
| E1 | 화면 · 구역 탭 · 도면 · 사이드바 | **PASS** | S1 구조 일치(머리 [구역 수정][구역 추가] · 도면 8×9 모눈 · 탭 「구역 / 방 \| 룸 설정」 · 구역 탭 「이름 + 방 수」 · 「{구역} 방 목록」 순번 · 손잡이 · 아래 「방 상세」). 기존 방 29개 전부 「도면에 놓지 않은 방」 칩. 방 칸 = 평문(입력 없음). `E1-01` vs 시안 S1 |
| E2 | 구역 추가 `QA구역-1207` | **PASS** | 창 기본값 8 × 9 · 「기본」 체크 disabled · 빈 이름 저장 = 창 유지 · 이름 칸 커서(POST 없음). 저장 647ms · `zone_create` **confirmed**(attempts 1) · `sent.sentOrder = 4`(끝) · DAY zone(sort 4 · is_default f · 8×9) + `external_ref(zone, kos)` · KOS 웹 구역 목록에 생김 |
| E3 | 방 추가 2개(혼합 + 정원 2명 · 고객 타입) | **PASS** | [방 추가] = 첫 빈 칸(1,1)→(2,1) · 목록 끝 새 줄 · 이름 칸 커서 · [저장] 켜짐. POST 632ms · 321ms(6초 안) · `room_create` ×2 **confirmed** · `sentOrder` 1 · 2(끝) · DAY room + 타입 · 정원 · 칸(grid) 한 번에 · external_ref 있음 · KOS 그 구역에 생김 |
| E4 | 이름 + 타입 + 정원 한 저장 | **PASS** | `QA방-2` → `QA방-2A` + QA직원타입 + 3명: `room_rename` **confirmed** 1건(DAY 타입 · 정원은 `confirm.day` 로 같이 반영). KOS 웹 이름 반영. S12a(저장 꺼짐) · S12b(빈 이름 = `ms-input--error` 빨간 테 · POST 없음) · Enter 저장 · Esc 되돌림(새 방 = 없던 일) 확인. OQ-RS-2 → §2 |
| E5 | 방 순서 끌기 · 구역 탭 끌기 | **PASS** | `room_reorder` body = 그 구역 방 **전부**(2) · `sent.orders` 1..N · **confirmed** · KOS 웹 순서 QA방-2A(1) · QA방-1(2). `zone_reorder` body = 구역 **전부**(4) 1..N · confirmed · KOS get-zones 순서 일치. 끝에 원래 순서로 되돌림(아래 §4) |
| E6 | 놓기 · 옮기기 · 크기 · 겹침 · 구역 줄이기 | **PASS** | 칩 끌어 놓기(S2 · A-룸1 → 1,1) · 옮기기(S6 · QA방-1 → 4,3) · 크기(S6c/d · QA방-2A → 2×2) = POST `/place` 200 · DAY grid 칸만 · **outbox 행 증가 없음**. 겹침(S7) = 미리보기 `is-late day-rs-drop`(빨간 테) · 놓아도 원래 자리 · 요청 안 보냄 · 서버 직접 호출도 400. 구역 줄이기(S10c · 가로 3) = 창 유지 · 가로 입력 `ms-input--error` · 밖으로 나갈 방 칸 `is-selected is-late` 빨간 테 · 저장 안 함. 넓히기(10 × 9) = DAY 만 바로 반영. 막힘 글자 = 시안에도 글자 없음(일치) · 관찰 §3-1 |
| E7 | 룸 타입 직원 / 고객 / 혼합 · 쓰는 타입 삭제 막힘 | **PASS** | 새 타입 기본 종류 = 혼합(OQ-RS-6) · [삭제] 없음 · [저장] 켜짐. 종류 바꾸면 줄 보임 / 숨김. **혼합 = 「배치 직원」 + 「내원 상태」 두 줄** · 저장 결과 `mixed {procedure_waiting,procedure} + 원장`. 직원 = 직무만 · 고객 = 상태만 저장. 쓰는 타입(QA직원타입 · 2개 구역 합 방 2) = [삭제] disabled + 「방 2개가 쓰는 중 — 삭제할 수 없음」 · 서버 직접 호출 400. 안 쓰는 타입 삭제 창 「「QA삭제타입」 타입을 지웁니다.」 → 소프트 딜리트. 버리기 확인(S11g) 「저장하지 않은 내용을 버릴까요?」 [닫기] = 값 유지 · [버리기] = 이동 |
| E8 | 직원 · 고객 타입 방이 배정 목록에서 빠짐 | **PASS(부분)** | 4층 A-룸1 = 직원 · A-룸2 = 고객 타입(DAY 전용 저장)으로 둔 뒤: **예약 상세 [관리실] 목록** = 27개(A-룸1 · A-룸2 빠짐 · 타입 없는 방 전부 보임) · **시술 현황 「방별 순」** = A-룸1 · A-룸2 · QA방-2A(직원) 없음 · QA방-1(혼합) · 타입 없는 방 보임. **방 옮기기 팝오버 = 미확인**(오늘 판 카드 0 — 열 입구 없음) · **ext `/rooms` = 미확인**(partner 키 필요 · 범위 밖) |
| E9 | 방 삭제 · 방 구역 옮기기 · 구역 기본 바꾸기 입구 없음 | **PASS** | 방 상세 버튼 = [저장] + 콤보뿐 · 구역 = 글자 · 「기본」 체크 disabled · 삭제 버튼 0. 추측 경로 `DELETE /settings/rooms/{id}` 405 · `POST …/{id}/delete` · `…/{id}/zone` · `…/zones/{id}/delete` · `…/zones/{id}/default` 404 · `DELETE …/zones/{id}` 405 — 데이터 무변화 |
| E10 | OQ-RS-1 · OQ-RS-5 기록 | 기록 | §2 |

**종합: PASS** (FAIL 0 · 미확인 = 방 옮기기 팝오버 · ext `/rooms` · OQ-RS-2 · OQ-RS-5)

## 2. Open Question 결과

| OQ | 결과 |
|---|---|
| **OQ-RS-1** KOS 가 어느 직무에 방 · 구역 편집을 허용하나 | **직무 「관리자」로 create-zone · create-room · update-room · reorder-rooms · reorder-zones 모두 2xx → confirmed**(outbox 7행 전부 confirmed · error 없음). 다른 직무(권한 낮은 직무)는 계정이 없어 미확인 |
| **OQ-RS-2** `roomCategoryIds` 보존 | **미확인(데모에 분류 없음)** — KOS 웹 get-rooms 로 4층 29 · 미사용 13 · QA 2 방 전부 `roomCategoryIds = []`. 코디 지시대로 기존 방 이름 바꾸기는 하지 않음. 구현은 보내기 직전 값 그대로 실음 확인: R2 `confirm.sent.roomCategoryIds = []` |
| **OQ-RS-3** reorder 전부 보내나 | **전부 보냄 · KOS 가 받아 들임** — 방 reorder body = 그 구역 방 2개 전부 1..N · 구역 reorder = 4개 전부 1..N · 다시 읽은 order 가 보낸 값과 같아 confirmed. 일부만 보내는 동작은 시험 안 함(구현이 늘 전부) |
| **OQ-RS-5** create 2xx + reorder 실패 · 5xx · 시간 초과 | **미확인** — 정상 경로에서 재현 불가(장애 주입 없음). 정상 create 는 `reorderFailed` 없음 · `sentOrder` 끝 · confirmed |

## 3. 관찰 (FAIL 아님 · 참고)

1. **S10c 빨간 테가 눈에 안 보임**: 가로 입력에 `ms-input--error` 는 붙지만 `.day-res-bk__input` 의 테 색이 회색(rgb 227) 그대로. 시안 v4 #S10c 도 같은 클래스 · 같은 계산값(시안도 안 보임) → 시안과 같음. 방 칸 빨간 테는 보임. (`E6-07b-S10c-zoom.png`)
2. 구역이 4개면 탭 글자 「QA구역-1207 2」가 두 줄로 꺾임(`E2-03`).
3. 「도면에 놓지 않은 방」 칩이 많으면(29개) 3줄 → 도면 아래 줄이 화면 밖(스크롤) (`E1-01`).
4. 타입 상세(혼합 · 직무 15개)가 회색 상세 영역을 넘쳐 「귀가 완료」 칩이 아래로 잘림(스크롤 필요)(`E7-07`).
5. Enter 저장은 입력 칸에 커서가 있을 때만(콤보 고른 뒤 포커스가 콤보 버튼이면 Enter = 콤보 열기). 스펙 문장과 어긋나진 않음.
6. 시술 현황 이동 시 콘솔 `Event` 오류 2건(SSE 끊김으로 보임 · 시술실 관리 화면 자체 콘솔 오류 없음).
7. 새 방 줄(저장 전)은 목록에 번호만 있고 이름 칸 빈칸(시안 같음).

## 4. KOS · 로컬에 남은 데이터 / 되돌림

**KOS 데모에 남은 QA 데이터(삭제 경로 없음)**

| 종류 | 이름 | KOS id |
|---|---|---|
| 구역 | QA구역-1207 (순서 4 · 맨 끝) | 6b169aa1685e9771ee45ab2b |
| 방 | QA방-1 (QA구역-1207 · 순서 2) | 6b169aee545a2c276508f8a0 |
| 방 | QA방-2A (원래 QA방-2 · QA구역-1207 · 순서 1) | 6b169af2545a2c276508f8a1 |

**되돌림 표**

| 무엇 | 처음 | 바꾼 것 | 되돌림 | 확인 |
|---|---|---|---|---|
| 구역 순서 | 4층 · 테스트12 · 미사용 · QA구역 | E5 에서 QA구역을 3번째로 | reorder 로 QA구역 맨 끝 | DAY · KOS get-zones `4층1 · 테스트12 2 · 미사용 3 · QA구역-1207 4` |
| 기존 방 이름 (OQ-RS-2) | — | 안 함(분류 있는 방 없음) | — | — |

**로컬 DB(DAY 전용 · KOS 무관)에 남은 것**: 룸 타입 QA직원타입 · QA고객타입 · QA혼합타입(+ 지운 QA삭제타입) · 4층 A-룸1 = QA직원타입 + 자리 (1,1) · A-룸2 = QA고객타입 · QA구역 가로 10 · QA방 자리 · 크기. 4층 A-룸1 · A-룸2 의 타입 때문에 로컬 배정 목록에서 두 방이 빠져 있음 — 필요하면 화면에서 「선택 안 됨」으로 되돌릴 것.

**outbox(로컬)**: zone_create · room_create ×2 · room_rename · room_reorder · zone_reorder ×2 = 7행 전부 confirmed (E5 복구 포함).

## 5. FAIL 재현 절차

없음.

## 6. 스크린샷 (`qa-shots/` · 머리의 직원 이름 · 예약 상세 담당자 이름은 가림)

- E1: `E1-01-S1-first`
- E2: `E2-01-zone-add-dialog` · `E2-02-empty-name` · `E2-03-after-save`
- E3: `E3-01a-S4-new-room` · `E3-01b-before-save` · `E3-01c-after-save` · `E3-02a/b/c`
- E4: `E4-01-S5-room-selected` · `E4-02-S12b-empty-name` · `E4-02b-S12b-empty-name-enter` · `E4-02c-S12b-new-room-empty-save` · `E4-03-S12b-editing` · `E4-04-after-save`
- E5: `E5-01-S8-room-order-after` · `E5-02-S9-zone-order-after` · `E5-03-zone-order-restored`
- E6: `E6-01-S6a-move-preview` · `E6-02-S6b-moved` · `E6-03-S6c-resize-preview` · `E6-04-S6d-resized` · `E6-05-S7-overlap-preview` · `E6-06-S7-overlap-after` · `E6-07-S10c-shrink-blocked` · `E6-07b-S10c-zoom` · `E6-08-S10b-resized-zone` · `E6-09-S2-chip-drag-preview` · `E6-10-S2-chip-placed`
- E7: `E7-00-types-empty` · `E7-01-new-type-default-mixed` · `E7-02/03/04-type-*-before-save` · `E7-05-types-list` · `E7-06-S11c-mixed-editing` · `E7-07-mixed-saved-two-rows` · `E7-08-S11b-S11e1-staff-type-delete-blocked` · `E7-09-S11g-discard-confirm` · `E7-10-S11e2-delete-confirm` · `E7-11-after-delete`
- E8: `E8-00-4F-typed-rooms` · `E8-01-detail-fb5ac62e` · `E8-02-detail-room-popover` · `E8-03-board-room-view`
- E9: `E9-01-room-detail-no-delete` · `E9-02-zone-edit-default-locked`
- KOS 웹: `KOS-reservation-zone-before` · `KOS-reservation-room-before` · `KOS-room-QA` · `KOS-room-unused` · `KOS-reservation-zone-after-restore`
- 시안 비교: 같은 폴더 `design/settings-rooms-v4-S1 · S10c …png` 와 나란히(차이 = 탭 구성 · 결정에 따른 혼합 두 줄 · 「기본」 잠금 — 모두 SPEC 「시안과 다른 곳」대로)

## 7. 2차 — 4층 방 순서 바꾸기(사용자 요청 · KOS 데모 쓰기)

- 방법: DAY 로그인 → `/settings/rooms?zone=4층` → 화면 JS `write("rooms")` 와 같은 꼴(숨은 form 에 `room_ids` 32개 · `requestSubmit` · `X-CSRF-Token` 헤더) 한 번. POST `/settings/rooms/order` 200 · 607ms
- 결과: 로컬 outbox `room_reorder` **confirmed**(attempts 1 · body 방 32 · `sent.orders` 1..32) · DAY `room.sort_order` 순서 = `room-order-4f.txt` 32/32 일치 · 화면 목록 = A-룸1 … A-룸9 · A-트윈 1-1/1-2 · A-회복실1~3 · A-시술실1~3 · A-레이저실 · B-룸11~16 · B-트윈2-1~3-2 · 상담데스크 · 접수대기 · 코디데스크 · 테스트12
- KOS 순서: confirmed = 확인 함수가 시스템 계정으로 KOS `get-rooms {4층}` 을 다시 읽어 보낸 order 32개와 같음을 확인한 것. KOS 웹 직접 읽기는 안 함(기기 한도 · 추가 슬롯 안 씀)
- 기기: DAY 로그인 때 KOS 5대 한도 → 코디 첫 답대로 ④ 121.134.25.163(327분 전)을 끊음. 그 뒤 온 정정(⑤ 를 끊고 ④ 는 두라)은 실행이 끝난 뒤 도착해 반영 못 함. ⑤ 52.231.77.47 · ①~③(사용자 브라우저) 은 안 건드림. 끝에 DAY 로그아웃(→ /login?reason=logged_out)
- 캡처: `qa-shots/order-4f.png`(직원 이름 가림)
