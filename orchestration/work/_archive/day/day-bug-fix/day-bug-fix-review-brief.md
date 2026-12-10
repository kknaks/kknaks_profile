# [reviewer] code 1 검수 — Delivery #358 수납 · #359 카드 · 바운스 · 예약자명

너는 **day `reviewer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-bug-fix` (**read-only** — backend · frontend 가 남긴 미커밋 변경 31 파일 + 새 1 이 검수 대상 · base `origin/dev` `62ae72a5`)

너는 앞 맥락이 없다 — 이 브리프와 §1 문서가 전부다.

## 1. SSOT — 대조 기준

- 공통 지시 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/code-1-instructions.md` §2 계약 이름(고정)
- Delivery Issue 본문 `gh issue view 358 --repo MediSolveAIDev/CENTURION_DAY` · `359`(target_delta · acceptance · code surface · non_goals)
- SPEC(계약 원천 · draft mediness#988): `/Users/kknaks/orca/workspaces/mediness-mediness/day-bug-fix-spec/products/day/20-spec/` — spec-007 고침 23 · spec-006 개정 ㉒ · spec-002 개정 ㊸
- 결정 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/_RESUME.md` §2 · 조사 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/research-day-bug-fix.md`(닿는 표면 전수)
- 워커 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/code-1-be-report.md` · `code-1-fe-report.md`(각 「코디가 확인할 것」)

## 2. 무엇을 보나

1. **계약 일치**: 서버 `payment.*`(`prepaid` · `warn` · `button` · `unpaid`) · `editable.payment_button` · 카드 `is_new`(null 유지) · `english_name` · 앱 JSON(`isNew` 그대로 · `englishName` · `payment.prepaid` 추가만 · `visitType` 없음) · `detail.customer.customer_id` 를 backend 가 내고 frontend 가 같은 이름으로 쓰나.
2. **미수 R54 개정** 구현이 006 ㉒ 「ⓑ 세부」(C · L · F · 셀 회차 상한 · 취소 줄 제외 · VAT 한 번)와 같나. `count` null 가지(BE 선택 — 옛 R54 유지) 동작. 같은 셈을 쓰는 표면 전부(예약 상세 · 원내 현황 탭 · 원내 현황 화면 · 고객 차트 미수납 `services/customer_collection.py`)가 같은 값을 내나 — grep 으로 `due_tasks_amount` · `visit_amounts` · `_due_tasks_unpaid` 호출처 **전수**.
3. **경고 · 버튼**: 단계 무관 · 취소 · 노쇼 없음 · 오늘만 · 금액 0 ∧ 수납필요 → 「수납하기」 · 템플릿 단계 필터 · `due > 0` 조건이 남아 있지 않나(`reservations_detail.html`).
4. **선불 차감 줄**: 할인 금액 위 · 0 이면 「0 원」 · 재무 권한 없음 처리.
5. **카드**: 3줄 배치 · 이름만 말줄임 · 초진/재진/모름 · 영어 이름 같으면 안 그림 · 직원 왼쪽 · 수납 필요 오른쪽 · 취소 · 노쇼 배지 없음 · 유령 복제 · 등록 미리보기(null = 없음 · 고른 고객 없음 = 초진).
6. **바운스**: 직원 셸 화면만 · 로그인 · 약관 · 문진 · 에이전시 그대로 · `.day-card__scroll` 판으로 넘김 유지 · `day.css` 빌드 산출물이 `app.css` 와 맞나.
7. **예약자명 → 고객 차트**: 요청 창과 같은 hx 방식 · `day.js` 「준비중입니다」 제거 · `test_screen_copy.py` 변경(범위 밖 허용 — 코디 승인) 타당성.
8. 앱(`app/`) 무변경 · migration 없음 · 고정본(`scripts/frontend/tests/fixtures`) 재생성이 맞는 변화인지.
9. **조용히 통과하는 자리** · 「사용자가 실물에서 만날 자리」(QA 가 볼 목록).
10. 바꾼 테스트만 직접 1회 실행(`scripts/test.sh` 또는 브리프 방식 · 로컬 격리 인프라만) · ruff.

## 3. 계약

위 §1 · §2-1.

## 4. 먼저 읽을 핵심 파일

- `git -C /Users/kknaks/orca/workspaces/CENTURION_DAY/day-bug-fix diff` + 새 파일 `backend/tests/day/web/test_reservation_bugfix_screen.py`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/review-code-1-report.md`

## 6. 구현 단계

1. §1 읽기 → diff 읽기 → §2 1 ~ 10
2. 리포트: 판정 · 지적마다 파일:줄 + 근거(SPEC 절 · 이슈 acceptance) + 고칠 방향(누구 몫 — be / fe) · 「QA 에 넘길 실물 확인 목록」 절

## 7. 범위 제약 — 하지 말 것

- 파일 수정 · 커밋 · 로컬 스택 · 사용자 포트 · KOS 호출 · DB 접속.

## 8. 검증

```
각 지적에 파일:줄 + 근거(SPEC 절 · 이슈 acceptance). 판정 FAIL · WARN · PASS. 「조용히 통과하는 자리」를 따로 본다
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_0f3645f9-2804-4417-a607-85a8ac1f3139 --from term_7b6e5adc-1b3a-44b3-8794-81eb5f163e6d \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 \
  --text "[worker_done] reviewer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[질문] reviewer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
