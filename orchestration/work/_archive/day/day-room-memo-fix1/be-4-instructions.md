# [backend] 4차 — origin/dev 새 커밋 #363 위로 rebase · 충돌 해결 (A+B 두 커밋)

상황: 우리 브랜치 = `7d00fdd5` 위 A `34da6cb4` · B `ed8eb04f`(태그 `prerebase-20261210-memo`). 그 사이 origin/dev 에 `c88405c6` #363(고객 결제 · Charty · 다른 개발 줄기 · 120파일)이 들어왔다. 겹치는 파일 17개 — `board_rooms.py`(follow_room_assign 이 `sequences` 여럿 · `ticketIds` 로 바뀜) · `customer_memos.html` · `day.js` · `day.css` · `app.css` · `routers/customers.py` · `services/customers.py` · `emr/*` · `source-map.json` 등. 코디가 rebase 를 시도하다 A 에서 2충돌로 abort 해 둠(작업트리 깨끗).

이번만 allowed_paths 를 **이 워크트리 전체**로 넓힌다(frontend 파일 충돌도 네가 푼다 · frontend 워커는 끝남).

1. `git rebase origin/dev` — 충돌마다 **#363 의 새 동작을 살리고 우리 변경(hold 걷어내기 · 직원 메모 공용 부품 · 2열 · 특이사항 원천)을 그 위에 다시 얹는다.** #363 쪽 코드를 지우지 마라. 판단이 갈리면 멈추고 [질문].
   - A: `follow_room_assign` hold 블록 제거만(#363 의 `sequences`/`ticketIds` 그대로) · `source-map.json` 은 해결 뒤 2b 절차로 다시 기록.
   - B: `customer_memos.html` · `day.js` · CSS — #363 이 고객 차트 메모/결제 쪽을 바꿨다면 그 위에 `memo_scope` · `pfx` · `ccMemoClick` · `[data-cc-memos]` · 미룸을 다시 적용. CSS 는 빌드로 `day.css` 재생성.
2. 커밋 두 개 그대로(메시지 유지) · **push 금지**.
3. 정형 검증 sync(2b · 3차 §4 절차) 다시 — source_commit 은 rebase 된 커밋.
4. 시험: 충돌 파일 관련 시험 + `./scripts/test.sh -q backend/tests/day/board backend/tests/day/emr backend/tests/devtools` + 고객 차트 · 예약 상세 화면/infra 시험 + `npm --prefix scripts/frontend run test` + CSS check. 전체 check.sh 는 코디가 마지막에 한 번.

보고 `be-4-report.md`(충돌 파일별 해결 · 새 HEAD sha · 시험 수치) 뒤 `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[worker_done] backend 4차(rebase) 완료 — <HEAD>" --enter`
