# [researcher] 문진 /q v2 — 시안 → 코드 · KOS 양식 · 제출 경로 조사

너는 **day `researcher` 워커**다. 앞 맥락 없음. 역할 문서 `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/researcher/role.md`(+ 같은 폴더) · 코드 규약 `CENTURION_DAY` `AGENTS.md`.
⏱ 오늘 저녁 배포에 같이 간다 — **빠르게 · 결정에 필요한 것만.** 길게 쓰지 마라.

## SSOT
- 시안 정본(읽기만 · 다른 워크트리 · 미커밋): `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/`(`index.html` · `form.json` · `qv2*.js` · `qv2.css` · `README.md`) — 브라우저로 열어 장면(`?s=`) 확인 가능(Playwright headless · scratchpad)
- 결정 기록: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/orchestration/work/day-chatting/design-feedback.md` F1 ~ F47 + 맨 아래 페이지 구성 + 「코디가 본 것」 A ~ G. **F44 · F45 · F47 이 최종**(앞 F 와 다르면 뒤가 이김). `design-1~4-report.md` · `design/` 는 중간본 — **보지 마라.**
- 이전 조사(참고): 같은 폴더 `research.md`
- 코드: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1`(branch `kknaksss/day-status-fix1` · HEAD `9e510895` · dev `f27c7fe0` 위 · 읽기만) — 지금 /q 문진 화면 · 서버 · KOS 양식 읽기 · 제출
- 스펙: `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec/products/day/20-spec/spec-007-reservation-detail.md`(문진 /q 절 — 고침 10 등) · spec-003(앱 문진 있으면)

## 질문 — 답 · 근거(파일:줄) · 확인됨/추정
1. **지금 /q 코드 지도**: 라우터 · 템플릿 · JS · CSS · 서비스 · 정책(`policies/questionnaire.py`) · 시험 — 파일 목록과 각 역할. 시안 장면별로 바꿀 자리 표(전수).
2. **KOS 양식 전체 선택지(day-chatting A)**: 코드가 KOS 양식을 읽는 경로 · 응답 꼴. dev DB · 캐시에 데모 지점 양식 원본이 있나(SELECT 만 · `/Users/kknaks/Library/Application Support/orca/claude-profiles/8654c561-bb3a-4c99-b3d7-e2d0da011a78/home/projects/-Users-kknaks-git-toy-pr2-kknaks-profile/memory/reference_day_vm.md`) · 없으면 KOS 내부 API 를 **읽기 1회**(데모 지점 · `~/.config/day/worktree-env-20261208-day-room-settings/kos-demo.env` 경로로 · 값 출력 금지 · 시스템 로그인 쓰면 끝날 때 해제) 로 메신저 · 방문 유형 · 시술 · 예산 · 건강 질문의 **선택지 전체 · isSubText · 필수 · 약관 2개**를 확인. 시안 `form.json` 과 다른 곳 표.
3. **제출 경로**: 쪽을 다시 나눠도 KOS `answers[]` 제출이 그대로 되나(질문 id 기준인지) · 「이메일」 질문 숨기고 기본 정보 값으로 채우기 · 메신저 · 방문 유형을 기본 정보로 옮겨도 양식 답으로 · 동의 2개(PERSONAL_INFORMATION required · ADVERTISEMENT) 제출 자리 · 시작 화면 동의가 [시작] 막기.
4. **재사용 부품**: 생년월일 달력 · DAY pick(국가번호 · 메신저 · 머리 언어) · `data-day-phone` · SNS 아이콘(새 에셋 — 라이선스 CC0 · 파일 자리) — 공개 페이지(/q · 로그인 없음 · CSP)에서 쓸 수 있나.
5. **i18n**: 6개 언어 글자(시안 `qv2-text.js`)와 지금 /q 글자 원천 차이 · 새로 넣을 글자(「여권 영문명으로 적어 주세요」 등) 자리.
6. **앱**: 앱에 문진 화면 있나(태블릿 보내기 = 웹 /q 인가) — 앱 변경 필요 여부.
7. **크기 · 위험**: S/M/L · 오늘 저녁까지 위험한 자리 · 줄일 수 있으면 무엇을 다음으로 미룰지 「정할 것」.

## 하지 말 것
코드 · 스펙 · DB 수정 · KOS 쓰기 · 실명 출력 · day-chatting 워크트리 파일 수정.

## allowed_paths
리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/questionnaire-research.md`

## 8. 검증
```
질문마다 답 + 근거(파일:줄 · git ref · 문서 URL). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```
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
  --subject "researcher(문진 조사) 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 \
  --text "[worker_done] researcher(문진 조사) 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
