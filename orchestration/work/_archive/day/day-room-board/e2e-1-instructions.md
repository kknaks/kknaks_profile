# [backend · e2e-1] 로컬 스택 + KOS DEMO 실물 — #289 A9 · OQ-110 ⓐ~ⓔ

같은 터미널 · 같은 맥락. **코디가 로컬 스택을 띄워 뒀다**: `http://127.0.0.1:11240`(`--migrate --kos-demo --scheduler` · DEMO 지점 · DB 0028 · 이 워크트리 미커밋 코드 · fix-3 까지). **스택 시작 · 멈춤 · 재시작 · 코드 수정 금지**(버그는 원인 file:line 만). 다른 스택(11040 등) 금지. 로컬 DB 는 SELECT 만(`deploy/local.env` · 포트 11242). 로그 `.run/*.log`.

## KOS 쪽 조작 = 네가 KOS 를 직접 부른다

- 계정 · 주소 · 헤더 관례는 앞 작업 지시서 그대로: `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술/orchestration/work/_archive/day/day-kos-call-notify/e2e-1-instructions.md` 「KOS 쪽 호출」 절(계정 `~/.config/day/kos-test-account.env` · 값 출력 금지 · 브라우저 헤더 · 끝나면 `revoke-active-sign-in`).
- KOS 단계 바꾸기(상담 → 시술 대기 등) · 방 배정 만들기 명령은 **코드(`emr/kos/writes.py`) · HAR(`/Users/kknaks/git/toy_pr2/kknaks_profile/reference/**/*.har` · `/Users/kknaks/Downloads/*.har`)에 있는 모양만**. 없으면 DAY 화면 API(점유 이동 · 예약 상세 관리실 등)로 만들고, 그것도 없으면 멈추고 `[질문]`.
- DEMO 지점은 다른 사람도 쓴다. **오늘 방문 중 네가 만든 것 또는 아무도 안 쓰는 것**만. 가능하면 시험용 예약을 새로 만들지 말고(만들어야 하면 질문), 끝나면 남긴 KOS 상태를 적어라.

## 시험 (각 10~20초 기다려 동기화 · DB SELECT + 로그 + KOS 조회)

1. **시술 대기 진입 → 자동 완료**: 「방 배정」 이 있는 상담 단계 방문을 KOS 에서 시술 대기로 → 다음 회차에 outbox op `change-tasks-complete complete:true`(sender = 시스템 계정 직원 · event `room_assign.auto_complete`) → KOS 조회에서 그 「방 배정」 완료 · KOS 카드에 「방 배정 준비중」 없음. **OQ-110 ⓐ**(기타 작업 complete=true 받아짐) · **ⓑ**(완료 때 방 · 배정 시각 변화) · **ⓔ**(시스템 토큰 쓰기 받아짐) 기록.
2. **DAY 경로**: DAY 에서 시술 대기로 옮기는 조작(시작 취소 등)이 있으면 그 경로로도 1회.
3. **[귀가 대기]**: DAY 웹 API 로 [귀가 대기] → 남은 「방 배정」 = 완료(취소 아님) 쓰기 · KOS 확인.
4. **점유 이동 → 자동 완료 순서**: 시술 대기 방문에 [방 옮기기 · 점유 이동] → 연쇄(add-flow-tasks → change-tasks-room ①②) 끝난 **다음** 회차에 새 「방 배정」 자동 완료(같은 회차 아님 — 규칙 41 ② · W1). **OQ-110 ⓒ**(완료된 기타 작업 change-tasks-room) 기록.
5. **복귀하기**: 4 의 점유 카드 [복귀하기] → `complete:false` → `DELETE` → change-tasks-room · **OQ-110 ⓓ**(완료된 「방 배정」 복귀 삭제) 기록.
6. **방 옮기기 목록**: 상담 대기 · 상담 진행 방문이 있는 방이 「배정됨」(`GET` 방 옮기기 목록 API).
7. **roomView**: `GET /api/board?sort=room` 응답에 ① 빈 방 · ② pre(stage · since) · ③ card · ④ hold(toRoom.title) 가 실제로 나오는지 · 스트림 `?sort=room` 첫 board 같은 값. 응답 원문 붙이지 말고 모양 · 건수만.
8. **예약 상세 관리실 「사용 중」**: 자동 완료된 「방 배정」 방이 시술 중엔 「사용 중」 · 귀가 대기 뒤엔 아님.
9. **실패 토스트 없음**(F2): 가능하면 생략(실패를 억지로 만들지 마라) — 시험 이름으로 대신 근거.
10. 배포 직후 모양: 이 스택 첫 회차(빈 DB → 오늘 일정 반영)에서 이미 시술 대기 이후인 방문의 자동 완료가 몇 건 쌓였나(OQ-116 · prod 첫 배포 때 한꺼번에 나가는 양 추정).

## 리포트

`/Users/kknaks/orca/workspaces/kknaks_profile/day-room-board/orchestration/work/day-room-board/e2e-1-report.md` — 맨 위 표(시험 × O/X · 수치 · 비고) · OQ-110 ⓐ~ⓔ 실측 · 남긴 KOS 상태 · 버그면 원인 file:line. 화면 스크린샷은 코디가 찍는다 — 7 에서 ①~④ 가 다 나오는 상태를 남기고 그 방 이름들을 리포트에 적어라. 완료 보고 원 브리프 §9 두 채널(subject 「backend 완료: e2e-1」 · 코디 term_968eb194-bdff-4189-b9a1-1b5c41fdabae).
