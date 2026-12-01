# [code 고침 2] 코드 검수 2 N1 · N2 (작은 고침)

워크트리 그대로(커밋 금지). 검수: `review-code-2-report.md` N1 · N2. 네 층 몫만.

- **frontend · N1**: `backend/day/static/day.js` `resSettle`(지금 :2713-2743)에서 표가 보이면 **ok · 실패 둘 다** `resRefresh()` 를 부른다 — KOS 실패 때 표 카드가 `보내는 중…`에 머물지 않고 앞 단계 모양으로 돌아오게(SPEC 007 ⑧ ②). 그 밖 손대지 마라. 바꾼 화면/JS 테스트만 1회.
- **backend · N2(고침 — 받아들이지 않음)**: 「이미 있는 작업」 판정에 **이 방문 [시술 대기] 조작의 「방 배정」 추가 쓰기 확인**도 넣는다. 방 배정 추가는 됐고 방 지정(W9) · 시술 작업이 실패했으면 다시 누를 때 방 배정은 **다시 만들지 않고** `_remaining` 이 남은 방 지정 · 시술 작업만 쌓게(KOS 에 방 배정 두 개 금지). 단위 테스트 1. pure 1회 · ruff. infra 는 Docker 무응답 — 돌리지 마라.
- 보고: `code-fix-2-<층>-report.md`(be · fe) · 완료 보고 두 명령(subject 「<층> 완료: code 고침 2」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448`).
