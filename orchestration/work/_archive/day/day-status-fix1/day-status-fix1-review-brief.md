# [reviewer] code 1 검수 — Delivery #352 A 고객 정보 모달 셋 · 예약 일시 / #353 B 원내 현황 · 시술실 관리

너는 **day `reviewer`(code) 워커**다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` (branch `kknaksss/day-status-fix1` · base origin/dev `4a507d0c` · **미커밋 변경 = 검수 대상** `git diff` + `git status` 의 새 파일). `AGENTS.md` 먼저.

너는 앞 맥락이 없다.

## 1. 기준

- 지시서(워커들이 받은 것): `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/code-1-instructions.md` · 계약 이름 `code-1-contract-names.md`
- 범위 표: 같은 폴더 `_RESUME.md` §2(A1 ~ A6 · B1 ~ B4 · WARN 처분 행)
- Issue: `gh issue view 352 -R MediSolveAIDev/CENTURION_DAY` · `353` (acceptance · non_goals)
- SPEC(mediness#987): `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec/products/day/20-spec/` spec-007 고침 21 · 003 ㉗ · 000 ⑲ · 011 고침 5 · 010 ⑥
- 워커 보고: 같은 폴더 `code-1-be-report.md` · `code-1-fe-report.md` · `code-1-app-report.md`
- 조사(닿는 표면 전수): `research-day-status-fix1.md`
- 사용자 스크린샷 `shots/01 ~ 09.png`

## 2 ~ 4. 볼 것

1. 범위 표 번호마다 코드가 있나 · SPEC 과 같나(누락 · 다르게 · 지어낸 글자).
2. **세 모달**(① `reservations_detail.html` 전 단계 · ② `reservations_book.html` 신규 고객 · ③ `customer_info_editor.html`)이 같은 기준(두 칸 1fr 1fr · 들여쓰기 · 발음 줄)인가 — 하나라도 빠지면 FAIL.
3. A2 공용 콤보 — 쓰는 곳 전부(`git grep -n "day-combo__list\|combobox("` 로 세라)에서 깨질 자리(오른쪽 끝 넘침 · 왼쪽 맞춤) · A5 `{시작}-{끝}` 글자 잔존 grep(웹 · 앱).
4. A4 저장 경로 — 빈 값 None · 한도 · KOS `phoneticName` · 권한 · 반영 대기 잠김 · 내국인 · 국적 빈 고객.
5. B1 배지 — 고정 「원장」 「실장」 잔존 grep · 직무 없음 = 이름만 · 방 상세 시술 섹션 `doctor_badge`.
6. B3 — afterSwap 자리 놓기(outerHTML 이면 새 요소 다시 찾기) · 판 번호 비교(같은 판 = 교체 0) · 바뀐 방만(n분 제외) · 다른 날짜 신호 무시 · 오른쪽 사이드 스크롤 유지 · 경쟁(신호 연달아 · 응답 순서 뒤바뀜) · 메모리 누수(리스너 중복 등록).
7. B4 — 방 누르기 · 사이드바 탭 = 사이드만 · 구역 탭 = 끼운 직후 자리 놓기 · 저장 뒤 전체 · 저장 안 한 값 guard.
8. 「조용히 통과하는 자리」 — 테스트가 못 보는 곳, 사용자가 실물에서 만날 자리.
9. 검증 재실행(건드린 테스트만 · 1회): `cd backend && uv run pytest -q <워커들이 만든/고친 테스트>` · `uv run ruff check <바뀐 파일>` · `uv run mypy day` · 앱 `cd app && flutter analyze`. 로컬 스택 · 사용자 포트 금지.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`

## 6. 산출물

리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/review-code-1-report.md` — 판정 FAIL / WARN / PASS · 지적마다 `파일:줄` + 근거(SPEC 절 · 범위 표 #) · 고칠 방향 · 「사용자가 실물에서 만날 자리」 · 검증 수치.

## 7. 하지 말 것

파일 수정 · 커밋 · 결정 다시 열기 · 로컬 스택 · KOS 호출.

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · DEC D-번호). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
