# [qa 2차] 재설계 로컬 e2e — [종료] 안에서 바로 방배정 · 틈 시나리오 15 · 시간 실측

너는 **day `qa` 워커**(1차를 한 그 세션)다. 규칙 · 환경 · 금지 · 완료 보고 형식은 1차 브리프와 같다:
`/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/day-room-hold-stg-qa-brief.md` §2 환경 · §5 · §7 · §9 를 그대로 따른다(1차 시나리오 표 E1 ~ E9 는 **옛 설계** — 이번엔 아래 표).

## 무엇이 바뀌었나(1차 뒤)

1차 때는 다음 10초 동기화가 방배정을 만들었다(약 20초 틈). **재설계**: DAY 에서 마지막 시술 [종료] 하면 **같은 조작 안에서** 「방 배정」 만들기 → 카드 방 넣기까지 보내고, 확인한 뒤에 응답한다(규칙 41 ⓐ · 직원 토큰). KOS 에서 끝낸 경우는 동기화 ⓑ `room_assign.auto_hold`(시스템 토큰)가 만든다. 보내기 직전 KOS 다시 읽기로 상태가 바뀌었으면 안 보낸다(`hold_not_needed:<이유>`). 방 없는 열린 「방 배정」은 새로 만들지 않고 다시 쓴다.

- 코드 = 워크트리 `9282f0b1`(PR #329). 스펙 = 개정 ㊱ + 고침 1 · 규칙 41 · X27 ~ X40(스펙 워크트리 경로는 1차 브리프 §1).
- 로컬 스택 = 방금 이 코드로 다시 띄움(11040 · scheduler 켬 · `--kos-demo`). dev 서버 worker · scheduler 멈춰 둠.

## 시나리오 = 검수 6차 끝 절 표 15개

`/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/review-6-report.md` 「e2e 에서 볼 틈 시나리오」 1 ~ 15 를 그대로 계약으로 쓴다. 재현이 안 되는 것(8 KOS 지연 · 12 만들기 거절 · 14 상세 읽기 실패 등)은 억지로 만들지 말고 **「재현 불가 — 이유」** 로 적는다(설정 · DB 바꾸기 금지).

## ⭐ 시간 실측(사용자 요청 — 이번 판의 핵심)

시나리오마다 초 단위로 잰다. 근거 = 브라우저 시각 + `external_outbox`(생성 · 보냄 · 확인 시각) + `event_log` + `.run/worker.log` 시각. 최소:

| 잴 것 | 어디서 |
|---|---|
| T1 DAY [종료] 누름 → 응답(토스트/카드 바뀜) | 브라우저(요청 시작 ~ 응답, network timing) — 시나리오 1 에서 **5회 이상** 재서 최소 · 중앙 · 최대 |
| T2 [종료] 누름 → KOS 에 「방 배정」 생김 · 방 들어감 | outbox confirmed 시각 + KOS 웹 |
| T3 KOS 시술 완료(상세 바뀜) ~ 「방 배정」이 방을 잡을 때까지 **KOS 방이 빈 시간** | KOS 웹 연속 새로고침(1초 간격 스크린샷/DOM) — 0초가 목표. 비면 몇 초인지 |
| T4 KOS 에서 마지막 시술 끝냄(13번) → ⓑ 가 방을 잡기까지 | KOS 조작 시각 → outbox confirmed |
| T5 DAY [귀가 대기] 누름 → 응답 · KOS 방 풀림 | 브라우저 + outbox |
| T6 409 로 막힌 시간(7번) | 첫 409 ~ 성공 |

리포트 맨 위에 **시간 요약 표**(T1 ~ T6 · 횟수 · 최소/중앙/최대)를 둔다.

## 끝

- 바꾼 상태 되돌림 표 · KOS 웹 로그아웃 · DAY 로그아웃.
- 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-시술현황-피드백/orchestration/work/day-room-hold-stg/qa-2-report.md` · 스크린샷 `qa-shots/2-*`(같은 폴더).
- 판정표 PASS / FAIL / 재현 불가 · FAIL 재현 절차 · 키/토큰/실명 0.
- 새 고객 · 예약을 KOS 에 만들어야 하면 먼저 [질문]. 방문이 모자라면 데모 방문을 화면 조작으로 상태를 옮겨 쓴다.
- 완료 보고 = 1차 브리프 §9 두 명령(subject `qa 완료: 로컬 e2e 2차 <판정>`). 코디 핸들 = dispatch preamble 값.
