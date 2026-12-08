# 리뷰 리포트 — day-room-board / code r6 · fix-8 확인(마지막) (2026-11-26)

대상 = r5 뒤 바뀐 것(be-fix-8 W1 · L1 · L2 · L3 / fe-fix-8 L5 / planner sync-6 L4 · L6 · W1) · 읽기만 · 리포 수정 0. 스펙 = `git fetch` 뒤 `origin/kknaksss/day-room-board-spec` **`c4867343`** 확인. [복귀하기] 오판은 지시대로 안 봄.

## 판정: WARN (FAIL 없음 · r5 W1 · L1 ~ L6 전부 닫힘 · 새 LOW 4)

### 검증(고친 시험만)

- `./scripts/test.sh -q` `board/test_customer_history_staff.py`(새) · `board/test_board_room_assign_send.py` · `board/test_board_room_assign_auto.py` · `board/test_board_kos_assignee.py` → **39 passed** · 같은 쿼리를 쓰는 `board/test_customer_chart.py` → **28 passed**(회귀).
- `node --test scripts/frontend/tests/board-room-view.test.mjs` → **9 pass / 0 fail**.

---

## r5 지적 닫힘

| ID | 결과 | 근거 |
|---|---|---|
| W1 | **닫힘** | `backend/day/queries/customers.py:74-86` `TaskRow.nurse` = 늘 None(속성) · `:408-413` 작업 직원 조회를 `role == DOCTOR` 로 좁힘 → 고객 이력 「간호 관리」 칸 사람 = 간호관리차트 기록(`nurse_log`) 작성자만 · 집도의 칸 그대로. 템플릿 무변경(`customer_history.html:112` 의 `t.nurse` 가 None). 시험 `test_간호관리차트_기록이_없으면_KOS_담당자가_있어도_간호_관리_칸은_비어_있다` — 실제 웹 요청(`/history`)으로 KOS 담당자 이름 안 보임 · 집도의 보임. 스펙 X21 ⓑ 문장 들어감(`c4867343`) |
| L1 | 닫힘 | `services/board_room_assign.py:179-200` 매개변수 `assignee` · 문장 「자동 완료 = 시스템 · [귀가 대기] = 누른 직원(없으면 시스템) — 규칙 25」 · `services/board_tasks.py:255-261` 변수 `assignee` |
| L2 | 닫힘 | `test_board_room_assign_send.py::test_방_쓰기가_실패하면_완료는_막히고_그_방문은_오늘_다시_안_쌓인다` |
| L3 | 닫힘(P1 참고) | `board_room_assign.py:113-136` `_failed_today` — 완료 op 본문만(`path` 가 `change-tasks-complete`) · 앞 쓰기 실패 땐 완료가 blocked failed 로 같이 잡힘(주석) |
| L4 | 닫힘 | SPEC-003 U-23 「칸 높이」 — 펼치기 · L13 되돌림은 **웹만** · 앱 ③ 내용 높이 |
| L5 | 닫힘 | `static/day.js:3944-3970` `fitRoomMemo` — 보이는 높이(`getBoundingClientRect`) − 접힌 높이 · 처음 잴 때 `runtime.resize`(ResizeObserver · 주인 `release` 때 끊김 · `WeakSet` 로 한 번만) · `transitionend` 위임 · 창 `resize` → `fitMemos`. 방 칸 밖이면 관찰도 안 붙임(시술대기 순 무영향). node 시험 2건 + 시술대기 순 회귀 · 변이 확인(fe 보고). 피드백 고리 없음(카드가 커져도 메모 상자 크기는 안 바뀜) |
| L6 | 닫힘 | SPEC-002 X21 ⓐ 「바로 시작도 시작하는 줄 전부의 KOS 담당자를 덮는다」 |

## 새로 깨진 곳

- 없음. `TaskRow` 는 위치 인자 하나가 빠졌지만 만드는 곳이 `queries/customers.py` 한 곳뿐이고 고객 차트 시험 28건 통과.

---

## LOW (전부 고침 대상)

| ID | 담당 | 파일:줄 | 무엇 | 고칠 방향 |
|---|---|---|---|---|
| P1 | backend | `services/board_room_assign.py:126` `ExternalOutbox.path.like("%change-tasks-complete")` | 업무 서비스가 **KOS 명령 경로 글자**를 안다 — AGENTS.md 「업무 코드 · 화면은 업체(KOS · Vegas)를 모른다 · 업체 차이는 `emr/<업체>` 에서 흡수」와 어긋남(다른 업체가 붙으면 이 판정이 조용히 빈다) | 완료 op 를 업체 무관하게 가린다 — 예: `expect` 에 `tasks.<seq>.status = "done"` 이 있는 op(우리 형식) · 또는 쌓을 때 event payload 에 완료 op id 를 적고 그 id 로 |
| P2 | backend | `queries/customers.py:81-85` `TaskRow.nurse`(늘 None) · `customer_history.html:112` `chart_cell(…, t.nurse)` | 값이 늘 None 인 속성과 그걸 넘기는 템플릿 인자 — 죽은 길(템플릿 무변경을 위한 것) | 다음 손볼 때 템플릿 세 번째 인자를 `none` 으로 · 속성 제거(지금은 그대로도 무방) |
| P3 | backend | `tests/day/board/test_customer_history_staff.py:45` | `'<span class="cc-proc-empty">-</span>' in response.text` 가 페이지 어디든 「-」 하나면 통과 — 그 줄 「간호 관리」 칸이라는 걸 보지 않음 | 그 시술 줄(`<tr>`)을 잘라 세 번째 `<td>` 를 확인 |
| P4 | backend | `board_room_assign.py:194-195` | `Skipped("assign_assignee", "no_system_account")` — [귀가 대기]에서는 「누른 직원도 시스템 계정도 KOS id 없음」인데 사유가 시스템 계정만 말함 | 사유 `no_assignee_account` |

## 직원이 실물에서 만날 자리

- 고객 이력 「간호 관리」 칸 — 간호관리차트를 안 쓴 줄은 「-」(전엔 시스템 계정 · fix-7 뒤엔 누른 직원 이름이 떴던 자리).
- 웹 방별 순 메모 펼침 — 지금 CSS 는 펼침 전환이 없어(`max-height: none`) 한 번에 펼쳐지고 줄이 메모 늘어난 만큼 같이 늘어남(fe 참고 — 애니메이션은 범위 밖).

## 참고

- [복귀하기] 오판 — 범위 밖(사용자 e2e).
