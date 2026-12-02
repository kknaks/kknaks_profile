# qa-2 — 실물 2: 현황판 시술실 이동 → [복귀하기] · 409 · 사진

- 코드: 워크트리 HEAD `cf2eba05`(그대로 · `--reload` API) · 2026-12-02 11:17 ~ 11:41 KST
- 환경: qa-1 과 같은 로컬 스택(API 11140 · PG 11142 · Redis 11143 · env `/private/tmp/day-qa1/`) + KOS 데모(`6a793cd9…`). 시스템 자리 = 직원 테스트 계정(imkrmin) · 공유 시스템 계정 안 씀.
- KOS 웹: Playwright(Chromium) — 병원 선택에서 **「세라미크의원 명동점 DEMO」만** 골랐고 이후 모든 경로가 `/6a793cd92416d118817a09b1/…` 인 것을 확인.
- 스크린샷 `qa-2/`: `k*` KOS 웹 구매 · `d*` DAY 예약/접수/시술 대기 · `b*` 현황판 이동/복귀 · `p*` 사진 · `c*` 귀가/세션 · `r*` 환불/정리.

## 결과 요약

| # | 시나리오 | 결과 | 수치 |
|---|---|---|---|
| 1 | 예약(DAY · 테스트 · 12:00 국내) | PASS | `reserve` confirmed 0.32s |
| 2 | 접수(DAY) | PASS | `recept` confirmed 0.34s |
| 3 | 수납(KOS 웹) — 가장 싼 「첫방문 테스트 / 옵션2(자갈턱 주름보톡스 제오민 1회)」 10,000원 + VAT = 11,000원 · **현금 · 직접 입력** | PASS(실수 1건 — 아래) | `initialize-purchase → add-pending-purchase-items → register-purchase` · `add-transaction → accept-purchase` 200. 시술권 1회 생김(k16) |
| 4 | DAY [시술 대기](오늘 ✓ · 시술만 진행 · A-룸3) | PASS | 체인 7건(`add-flow-tasks … change-tasks-complete`) 모두 confirmed · 총 ~4.6s · `flow_step=procedure_waiting`(d10) |
| 5 | **현황판 점유 이동(A-룸3 → A-시술실1) → [복귀하기] 켜짐** ×3 | **PASS** | 아래 표 — 누름 → 응답 2.04 ~ 2.05s → 버튼 켜짐 **2.06 ~ 2.20s** |
| 6 | **[복귀하기] → 원래 방** ×3 | **PASS** | 카드 A-룸3 복귀 0.73 ~ 1.92s · 작업 상태 원상(방 배정 done · 시술 ready · 둘 다 A-룸3) |
| 7 | **반영 대기 중 같은 방문 다른 조작 = 409(현황판)** | PASS(관찰 있음) | 탭 B 「이동」 0.53s 에 409 · 토스트 없음 · 팝오버만 닫힘 · ~4s 안에 B 화면이 새 상태(A-시술실1 + 복귀하기 띠)로 다시 그려짐(b3-B-*) |
| 8 | 사진 올리기(시술 전) | PASS(3회째) | 200 0.93s · `images_register` confirmed 0.57s · DAY `visit_photo` 생성(p04). 앞 2회는 401 — 원인 아래 F1 |
| 9 | 사진 지우기 | PASS(2회째) | 200 0.60s · `images_delete` confirmed 0.20s · DAY soft delete(p08). 1회째 `staff_login_required` — F1 |
| 10 | 귀가(DAY) | PASS(2회째) | 200 · `cancel-flow-tasks` + `change-flow-step` confirmed 0.60s · `completed`. **qa-1 B1(500 MissingGreenlet) 재현 안 됨** — HEAD 에서 고쳐짐. 1회째는 F1 로 `staff_login_required` |
| 11 | 시술권 환불(KOS 웹) | PASS | 결제 취소(현금 11,000원) → 완료 · `complete-purchase-refund` 200 · 「환불됨」 · 잔여 시술권 없음(r08) |
| 12 | 예약 취소 | 해당 없음 | 접수 → 귀가까지 간 방문이라 취소 대상 아님(KOS · DAY 모두 「귀가」) |

### 복귀하기 시간(현황판 · 누른 시각 기준)

| 회 | 점유 이동 응답 | [복귀하기] 켜짐 | 이동 큐(확정까지) | [복귀하기] → 카드 A-룸3 | 복귀 응답 | 복귀 큐 |
|---|---|---|---|---|---|---|
| 1 | 200 · 2.05s | **2.20s** | `add-flow-tasks` 0.33 · `change-tasks-room` 0.45 · 1.29s | 1.84s | 2.04s | `change-tasks-complete` · `cancel-flow-tasks` 0.51 · `change-tasks-room` 1.66s |
| 2 | 200 · 2.05s | **2.16s** | 0.35 · 0.34 · 1.52s | 1.92s | 2.04s | (같은 3건) confirmed |
| 3(409 경합) | 200 · 2.04s | **2.06s** | 1.31 · 0.39 · 0.39s | 0.73s | 0.71s | 0.52s ×3 |

- 응답 헤더: 세 번 모두 confirmed 경로라 `X-Day-Write-Status` · `HX-Trigger` 없음(설계대로 — pending/unknown 때만 붙음). writeStatus = DB `external_outbox` 로 확인(전부 `confirmed`).
- 이동 전 · 복귀 뒤 상태(DB): 방문 방 A-룸3 · `procedure_waiting` · 작업 1 「방 배정/」 done(A-룸3) · 작업 2 「자갈턱 주름보톡스 제오민」 ready(A-룸3). 이동 중: 작업 1 · 2 → A-시술실1, 작업 3 「방 배정/」 ready(A-룸3 · 점유) 추가. 복귀하면 작업 3 취소 · 1 · 2 A-룸3.

## 발견

- **F1(중요) 사진 탭 → `day.import_visit_photos` 가 시스템 로그인을 새로 만들어 기기 5개 한도에서 연쇄로 다른 로그인을 끊는다.**
  - 사진 탭을 열 때마다(5초 뒤 다시 읽기 포함) `import_visit_photos` 가 돈다(오늘 8회 · 02:27:29Z ~). 그때마다 KOS 시스템 sign-in → 한도 → 「revoked 1 oldest same-tag sign-in」 → 다른 시스템 클라이언트 토큰이 401 → 그 클라이언트가 다시 sign-in → 또 가장 오래된 같은 표시 로그인을 끊음(02:27:30 · :32 · :49 · 02:28:02 · 02:32:51 · :52 …).
  - 이번 환경은 시스템 자리 = 직원 계정(브리프 지시)이라 **직원 토큰까지 끊겨** 사진 올리기 401(`images_register` failed · kos_rejected · 「upload 1/1: HTTP 401」 ×2) · 사진 지우기 · 귀가가 `staff_login_required` 로 실패하고 화면은 「로그인 시간이 끝났습니다」로 튕김(p06). 로그인을 다시 하고 세션을 줄인 뒤 같은 조작은 모두 PASS.
  - 운영 영향 추정: 직원 계정은 다르니 직원은 안 끊기지만, 같은 시스템 계정 · 같은 표시를 쓰는 **다른 시스템 클라이언트(동기화 · 큐 발송)** 끼리 서로 끊고 다시 들어가는 일은 그대로 일어날 수 있다(공유 시스템 계정은 이미 5기기 한도가 차 있다고 함). backend 확인 필요 — 가져오기 작업이 토큰을 재사용하지 않고 매번 sign-in 하는지.
  - 근거: `.run/worker.log` 의 `KOS sign-in limit — revoked 1 oldest same-tag sign-in` · `KOS internal 401 — token refresh` 시각과 `Executing task day.import_visit_photos` 시각이 맞물림. KOS 활성 로그인 목록에서 `local` 표시가 2분 안에 3개 새로 생김.
- **F2 현황판 409 화면**: 토스트 없음 · 팝오버만 닫히고 아무 안내 없음. 화면은 ~4s 안에 다시 그려져 최종 상태는 맞다(b3-B-409-1s → b3-B-after-4s). 직원은 「왜 안 옮겨졌지」를 알 수 없다(qa-1 O2 와 같은 류).
- **F3 DAY 수납 정보가 미결제 초안까지 합산**: 예약 상세 「상품 합계 22,000 / 수납 필요 11,000」(d06 · d07) — 실제 결제 11,000원 1건 + 미결제 초안 11,000원.
- F4(사소) 사진 올리기 폼에 버튼이 없어 콘솔 오류 `hx-disabled-elt "find button" returned no matches`(사진 탭 열 때).
- [복귀하기] 켜짐 시간은 응답(서버가 확정까지 기다림 ~2.0s) 바로 뒤(+0.02 ~ 0.15s). 화면에서 체감 「누르고 2초 뒤 켜짐」 — 브리프 기준(1 ~ 2초)의 경계.

## 실수 · 정리 못 한 것

- **미결제 구매 초안 1건 추가로 생김** — KOS 웹 수납 화면을 스크립트로 두 번 열어 `initialize-purchase → add-pending-purchase-items → register-purchase` 가 두 번 돌았다(11:21:52 · 11:22:06 KST). 11:22:06 건만 결제 · 환불. 11:21:52 초안은 코디 지시대로 [이어서하기] → 항목 제거 → **「구매항목 없음 · 0원」** 으로 만들었으나 미결제 기록 자체는 남음(KOS UI 에 삭제 없음 · [구매 변경하기]는 초안에서 꺼져 있음). 구매 id 는 UI 에 안 보여 못 적음 — **스케줄 `0a957569-1c9c-4b49-8ad1-cb27344fcb0e` · 수납 일시 2026-12-02 11:21:52 KST · 수납 담당자 임주민**(r15). 이후 스크립트는 한 브라우저(CDP)에 붙어 화면을 한 번만 열도록 바꿈.
- 같은 고객의 다른 미완료 수납(2026-12-01 22:36 · 윤아영 · 877,800원)은 다른 사람 것 — 손대지 않음.

## 전후(KOS 데모 · 「테스트」 고객)

| | 전 | 후 |
|---|---|---|
| 오늘 예약 | (다른 사람의 16:00 · 17:00 귀가 · 17:00 · 17:30 취소) | + 12:00 국내 1건 → 접수 → 시술 대기 → 귀가 |
| 구매 | 없음(어제 타인 미완료 1건) | 옵션2 11,000원 현금 → **환불됨** · 미결제 초안 1건(0원 · 구매항목 없음) |
| 시술권 | 없음 | 없음(환불로 소멸) |
| 사진 | 없음 | 올렸다 지움(DAY soft delete · KOS `delete-visitor-images` confirmed) |

## 세션 · 스택 정리

- DAY 로그아웃(204) · `stop.sh`(api · worker · scheduler · 컨테이너 stop · 볼륨 유지).
- imkrmin KOS 로그인: 이번 실행의 `local` 표시 로그인 전부 해제 + KOS 웹(Chromium) 로그인 해제 → **남은 것 1건(00:25Z · 다른 IP · 내 것 아님 · 손대지 않음)**.
- 중간에 세션 한도 때문에 내 `local` 시스템 로그인 일부를 직접 해제함(F1 대응 · 내 것만 · 시각으로 골라서).
- 레포 변경 없음 · 커밋 없음. 임시 파일 `/private/tmp/day-qa2/`(스크립트 · KOS 웹 프로필).
