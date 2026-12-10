# [reviewer] code 3 검수 — Delivery #357 D 문진 /q v2 (+ 문진 dial region)

너는 **day `reviewer`(code) 워커**다. 역할 문서 `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/reviewer/role.md`(+ 같은 폴더). 앞 맥락 없음. ⏱ 오늘 저녁 배포 — FAIL 급 먼저 · 짧게.

작업 워크트리(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` — HEAD `9e510895`(A·B·C 검수 끝) **위 미커밋 변경 = 검수 대상**(`git diff` + 새 파일). `AGENTS.md` 먼저.

## 1. 기준
- Issue `gh issue view 357 -R MediSolveAIDev/CENTURION_DAY`(contract v3 · 완료 조건 A2b 약관 2개)
- SPEC-007 고침 22(mediness#987 `59ecdda2`): `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec/products/day/20-spec/spec-007-reservation-detail.md`
- 시안 정본(읽기만): `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/` · 결정 `…/day-chatting/orchestration/work/day-chatting/design-feedback.md`(F44 · F45 · F47 최종)
- `…/day-status-fix1/_RESUME.md` §2 D 결정 · `questionnaire-research.md` · `prod-agreements-check.md` · 보고 `code-3-fe-report.md` · `be-dial-region-report.md`

## 2 ~ 4. 볼 것
1. **제출 본문 회귀 0** — answers = 질문 id · 이메일 질문 답 · 메신저 · 방문 유형 답 · 약관 agreed · 기본 정보 칸이 옛 화면과 같은 서버 계약(스키마 · 서버 시험)으로 가나. 쪽 묶음이 질문을 잃지 않나(표 밖 = 시술 끝).
2. 약관 1개 · 2개 · 필수만 [시작] 막음 · 링크 · 언어별 제목.
3. 필수 빨강 · [다음] 늘 켜짐 · 건강 8 · 언어 · 기본 4.
4. 공개 페이지 CSP · 인라인 0 · SNS 아이콘 에셋 라이선스 · 외부 요청 0.
5. 6개 언어 글자 · `test_screen_copy` 근거.
6. 이전 /q 시험 · 다시 보내기(KOS 제출 재시도) · 토큰 만료 · 이미 낸 문진 화면.
7. 검증 재실행(건드린 시험 1회) · ruff · `npm --prefix scripts/frontend run check`. 로컬 스택 금지.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정 금지. 산출물은 브리프가 지정한 리포트 파일 1개뿐)`

## 6. 산출물

리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/review-code-3-report.md` — 판정 FAIL / WARN / PASS · 지적마다 `파일:줄` + 근거(SPEC 절 · 범위 표 #) · 고칠 방향 · 「사용자가 실물에서 만날 자리」 · 검증 수치.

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
