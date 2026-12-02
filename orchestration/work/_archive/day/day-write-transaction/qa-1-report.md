# qa-1 — 로컬 웹 실물 확인: 상담 만들기 본문(M1) + 쓰기 원칙 화면 흐름

- 대상: 워크트리 `day-write-transaction` · PR #318 `1561f183` · 2026-12-02 09:25 ~ 09:46 KST
- 환경: 로컬 스택(API 11140 · PG 11142 · Redis 11143 — 쓰지 않던 포트) + KOS 데모 지점(`--kos-demo --scheduler`).
  env 는 `/private/tmp/day-qa1/`(`local.env` · `kos-demo.env` — 시스템 계정 자리에도 imkrmin 테스트 계정). 레포 파일은 고치지 않음.
- 브라우저: Playwright(Chromium 1600×1000 · ko-KR · Asia/Seoul) · 스크린샷 `qa-1/`(번호 = 아래 표).
- 데이터: 허용 고객 2명만 KOS 쓰기에 사용 — 「테스트」(`6b0e6ad5…`) · E2E 시험 고객(`6b083e1b…` · KOS 이름 「E2E SHINGYU f86f76 (시험)」).

## 결과 요약

| # | 시나리오 | 결과 | 근거 |
|---|---|---|---|
| 1 | 예약 등록(테스트 · 10:30 국내) | PASS | `reserve` confirmed 0.71s · 표에 카드(05) |
| 2 | 접수 | PASS | `recept` confirmed 0.46s(07) |
| 3 | **M1 상담 만들기** — 신분증 확인 + 상담사(구지윤) + 관리실(A-룸1) → [상담 대기] | **PASS** | 체인 `add-flow-tasks`(1.28s) → `change-tasks-room` · `change-flow-step` · **`create-consultation`** 모두 confirmed(총 ~2s). DAY `consultation` 행(상담사 구지윤 · KOS id 연결) 생성 · 화면 머리 「상담 대기」 · 카드 「상담사 구지윤」(15) |
| 3a | 상담사 바꾸기(있는 상담 → `change-consultation-counselors`) ×4 | PASS(지연 있음) | 4회 모두 최종 confirmed. 그중 2회는 2xx 뒤 6초 다시 읽기에서 안 맞아 `unknown`("value not reflected") → 다음 동기화가 ~4s 뒤 confirmed(총 9.6 ~ 10.1s). 2회는 1.06s · 1.56s |
| 4 | **첫 상담 메모 고치기**(고객 차트 → 방문기록 → 상담 메모) | PASS | `consultation_record_memo` confirmed 0.28s · DAY `consultation_note` 반영 · 화면 반영(26) |
| 5 | 현황판 방 이동 → **[복귀하기] 1~2초** | **미검증** | 조건 맞는 방문 없음 — 아래 「미검증」 |
| 6 | 반영 대기 중 같은 방문 다른 조작 = 409 | PASS(예약 상세 경로) · 현황판 경로 미검증 | 탭 A 관리실 변경 직후(150ms) 탭 B 상담사 변경 → `PUT …/counselor` **409 · 본문 0바이트 · 토스트 없음**(47 · 48 · 50) |
| 7 | 예약 상세 쓰기 1종(관리실 변경 `change-tasks-room`) | PASS | confirmed 0.40 ~ 1.46s(한 번은 6.75s) |
| 8 | 공지 저장 → 비우기(원복) | PASS | `notice` create confirmed 0.22s · 토스트 「공지를 저장했어요」(44) · 비우기 = KOS delete confirmed · DAY 행 soft delete(46) |
| 9 | 사진 올리기 · 지우기 | **미검증** | 사진 탭은 현황판 차트 안 — 시술 줄이 있어야 열림(아래) |
| 10 | 펜차트 | 해당 없음 | 웹 화면 없음(브리프대로) |
| 11 | 정리 — E2E 예약 취소 | PASS | `cancel-reservation` confirmed 1.32s(52) |
| 12 | 정리 — 테스트 방문 [귀가 처리] | **FAIL(500)** | KOS 쓰기는 됨(`cancel-flow-tasks` · `change-flow-step` confirmed · DAY `flow_step=completed`) · 응답 500 — 아래 B1 |

`external_outbox` 최종: 테스트 방문 seq 1 ~ 17 전부 `confirmed` · E2E 방문 seq 1 ~ 2 `confirmed` · 공지 2건 `confirmed`. `failed` · `unknown` 남은 행 0.

## 사용자가 실물에서 만날 자리(이상해 보이는 화면)

1. **[귀가 처리] → 500, 화면은 그대로**(54). KOS 에서는 귀가가 끝났고 뒤 카드도 회색이 되는데, 열린 상세는 머리 「상담 대기」 · [귀가 처리] 버튼이 그대로 켜져 있고 오류 토스트도 없다. 직원은 실패로 알고 다시 누르게 된다. (B1)
2. **409 뒤 상세 바닥이 죽은 모양**(47 · 50). 토스트가 아예 없고(본문 0바이트), 바닥 줄의 상담사 · 관리실 버튼이 회색이 되며 **[귀가 처리] 버튼이 사라진다**. 관리실 글자는 옛 값(A-룸1, 실제는 A-룸2)으로 10초 넘게 남는다. 왜 안 됐는지 알 수 없다.
3. **상담사 바꾸기가 6초 넘게 멈춘 것처럼 보임**(17 · 20). 버튼을 누르면 [귀가 처리]가 회색 + 위쪽 진행 막대 ~6.4s, 그 뒤 200 인데 토스트 없음. 카드 「상담사 …」 글자는 ~10s 뒤(동기화 확인 뒤)에야 바뀐다. 4번 중 2번 일어남.
4. **예약 등록이 6초 넘게 걸리는 경우**(31). 두 번째 등록은 `reserve` 확인이 6.5s(다시 읽기 6초 안에 안 맞음) — 모달 [예약 등록]이 6초 넘게 회색. 첫 번째는 0.7s.
5. **[상담 대기]가 400 인데 이유가 금방 사라짐**(12) — 「방 배정」 이름을 못 구한 경우(B2). 토스트가 뜨지만 3초 안에 사라지고, 버튼은 다시 눌러도 같은 결과.
6. 예약 등록 고객 찾기: 기존 고객 「테스트」가 결과에 있어도 「'테스트' 새 고객으로 등록」이 같이 보인다(03) — 잘못 누르면 KOS 에 같은 이름 고객이 생긴다(설계 의도인지 확인 필요).
7. 신분증 확인 체크박스는 누를 때마다 바로 저장(확인 없음) — 다시 누르면 조용히 해제된다(QA 중 실제로 한 번 해제됐다 다시 체크).

## 결함 · 관찰 상세

- **B1 [귀가 처리] 500** — `routers/reservation_detail.py:583` → `services/reservation_care_writes.py:693 discharge` → `reservation_detail_care.py:41 counselor_of` 에서 `visit.id` 를 읽을 때 `sqlalchemy.exc.MissingGreenlet`. 쓰기 정착(commit) 뒤 만료된 ORM 객체 속성을 다시 읽는 것으로 보임(상담이 있는 방문). 재현: 상담 대기 방문 → 귀가 사유 입력 → [귀가]. 서버 로그 `/private/tmp/day-qa1/api.log` 00:44:17Z.
- **B2 「방 배정」 이름이 과거 작업에서만 나옴** — `_room_assign`(`reservation_care_writes.py`)은 기타 작업 id 는 연결 설정에서, **이름은 `visit_task` 과거 행**(`is_room_assign ∧ etc_task_title`)에서 찾는다. 과거 행이 없는 병원(새 연결 · 로컬처럼 오늘만 동기화한 사본)에서는 [상담 대기]가 400 `room assign task is not configured`. `etc_task_type` 에 같은 id 의 이름(「방 배정/」)이 이미 있다. 운영은 이력이 있어 드러나지 않을 수 있음. (QA 는 로컬 DB 에만 삭제 표시한 이력 행 1개를 넣고 진행.)
- **O1 2xx 뒤 6초 다시 읽기 불일치** — `change-consultation-counselors` 2/4, `reserve` 1/2, `change-tasks-room` 1/4 가 6초 창에서 안 맞아 `unknown` → 다음 동기화(10초 주기)가 confirmed. 최종 값은 모두 맞음. 화면 요청은 그동안 6초+ 묶임(SPEC 대로이나 체감 큼). KOS 반영 지연인지 다시 읽기 대조 필드 문제인지는 backend 확인 필요.
- **O2 409 본문 비어 있음** — 브리프의 「토스트 글자 비어 있음」과 같음. 예약 상세에서는 토스트 요소 자체가 없다(위 2번).

## 미검증

- **현황판 방 이동 → [복귀하기] · 현황판 409**: 방 이동은 시술 카드(시술 대기 · 진행)에서만 된다. 허용 고객 2명 모두 시술권 0 → [시술 대기] 불가(시술권 줄 필수). 코디 답(b)으로 데모 시드 고객도 봤으나 오늘 예약 5건 모두 시술 대기 아님 · 시술권 번들 0(홍길이 구매 1건도 번들 0 · 39). 새 구매 금지라 미검증. 방별 순 화면에 상담 대기 행은 읽기 전용으로 보임(29).
- **사진 올리기 · 지우기**: 사진 탭은 현황판 차트 안이고 차트는 시술 줄에서만 열린다. `/board/visits/{id}/chart` 를 주소로 열면 현황판으로 303(40). 같은 이유로 미검증.

## 환경 메모(재현 시 주의)

- 동기화는 오늘 일정만 가져와 허용 고객 2명이 로컬 사본에 없었다 — 로컬 DB 에 고객 행 + `external_ref`(KOS id) 만 넣고 진행. 예약 생성 뒤 동기화가 실제 KOS 값(차트 번호 631 · 601 · 이름)으로 덮었다.
- **같은 워크트리에서 다른 워커가 `pen_charts.py` 를 고치는 중**이라 `--reload` API 가 00:39Z 부터 여러 번 재시작 → 진행 중 요청이 끊겼다(34 ~ 38 은 그 영향 받은 첫 409 시도). 00:40Z 부터 API 만 `1561f183` 고정 사본(`git archive` → `/private/tmp/day-qa1/src`, reload 없음)으로 돌렸다. worker · scheduler 는 시작 때(00:26Z) 코드 그대로. 00:39Z 이전 관찰은 영향 없음.

## 정리

- 스택 내림: API(내 프로세스) 종료 · `stop.sh`(worker · scheduler · 컨테이너 stop). 볼륨은 남김.
- DAY 로그아웃(204) · imkrmin `(local)` KOS 로그인 2건(이번 실행 00:26Z · 00:27Z) `revoke-active-sign-in` 으로 해제 → 남은 `local` 0. 다른 표시의 로그인 1건은 손대지 않음.
- KOS 데이터: E2E 예약 취소 · 테스트 방문 귀가(완료) · 공지 비움. 테스트 방문의 상담(상담사 김예나 · 메모 「QA 첫 상담 메모 0935 …」)은 KOS 에 남음.
- 레포 변경 없음(워크트리의 `pen_charts.py` · 테스트 파일 변경은 다른 워커 것).
