# [reviewer_doc] day-bug-fix SPEC 개정 1 검수 — 006 ㉒ · 007 고침 21 · 002 ㊸

너는 **day `reviewer_doc` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-bug-fix-spec` (**read-only** — planner 가 남긴 미커밋 변경이 검수 대상)
base 브랜치: `origin/main` `3267a1ff`

너는 앞 맥락이 없다 — 이 브리프와 §1 문서가 전부다.

## 1. SSOT — 대조 기준

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/_RESUME.md` §1 · §2 ← 사용자 피드백 · 결정 표(**정본** — SPEC 이 여기와 다르면 SPEC 이 틀림)
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/research-day-bug-fix.md` ← 코드 사실 · 2차 KOS 원문
- planner 지시 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/day-bug-fix-spec-brief.md` §2 표 · planner 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/planner-1-report.md`(「미결 · 주의점」 1 ~ 8)
- 검수 대상: `git -C /Users/kknaks/orca/workspaces/mediness-mediness/day-bug-fix-spec diff` (6 파일)
- 코드(읽기만): `/Users/kknaks/git/CENTURION_DAY` `origin/dev` `62ae72a5`(`git show` 로만)

기대는 개념: `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/para/areas/concept/qa/input-space-enumeration.md` — 미수 · 버튼 케이스가 조합 표로 닫혔는지 본다.

## 2. 배경 / 무엇을 보나

1. **누락 · 어긋남**: _RESUME §2 각 결정 행이 SPEC 문장으로 있고 결정과 같은가(planner 대조표 R1 ~ R21 을 직접 다시 대조).
2. **발명**: 결정 · 리포트 · 코드에 근거 없는 정책 · 화면 글자 · KOS 칸이 있나. 앱(003) 계약을 바꾸지 않았나(추가만인가).
3. **코드 사실**: SPEC 이 적은 코드 자리 · 칸이 `62ae72a5` 와 맞나(`reservation_amounts.py` · `reservation_treatments.py` `WARN_STAGES` · `reservation_detail.py` `PAY_STAGES` · `reservations_detail.html` · `reservations_parts.html` · `day.js:4660` · `models/visit.py` `customer_id` NOT NULL · `product_option.price_amount`).
4. **미수 R54 개정**이 2차 원문(산 count 1 · 같은 옵션 줄 2)과 「결제 직후 플래그 늦게 꺼짐」 둘 다 맞게 닫는가 — L(o) · F(o) · 셀 회차 상한 정의가 일관되고 이중 셈 · 0 셈 구멍이 없는가. VAT 한 번(OQ-R53) 처리가 Delivery 확인 조건으로 충분한가.
5. **planner 주의점 의견**: ③ 버튼 자리 해석(오늘 ∧ (시술 대기 ~ 귀가 대기 ∨ payment_required)) · ④ 취소 · 노쇼 방문에도 경고가 켜짐(사용자 의도 「수납필요면 확인」에 비춰 맞는지) · ⑤ 짧은 카드 잘림 OQ · ⑥ 미리보기 카드 · ⑦ 바운스 자리 002 · ⑧ JSON 이름.
6. 문서 사이 정합(006 ↔ 007 ↔ 002 ↔ 011 원내 현황) · OQ 가 남은 것만인지.

## 3. 계약

해당 없음(검수).

## 4. 먼저 읽을 핵심 파일

- diff 전체 · planner-1-report 대조표 · research §3-3 · §3-5 · 2차 §2-3

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정·생성 금지. 산출물은 브리프가 지정한 리뷰 리포트 파일 1개뿐)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/review-doc-1-report.md`

## 6. 구현 단계

1. §1 읽기 → diff 읽기
2. §2 1 ~ 6 확인 · lint 직접 실행
3. 리포트: 판정(PASS / WARN / FAIL) · 지적마다 파일:줄 + 근거 + 고칠 방향 · 「planner 주의점 의견」 절

## 7. 범위 제약 — 하지 말 것

- 파일 수정 · 커밋 · 결정 다시 열기(결정이 이상해 보이면 「사용자 확인 필요」로만 적는다).

## 8. 검증

```
SPEC 을 _RESUME §2 결정 · 조사 리포트 · 코드에 대조. lint-pipeline --strict 로 products/day/ ERROR 0. 각 지적에 파일:줄 + 근거. 판정 FAIL/WARN/PASS
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_0f3645f9-2804-4417-a607-85a8ac1f3139 --from term_82da09a0-4018-43f9-9452-ca644f100709 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
