# [qa] 로컬 실물 검수 — #352 A 고객 정보 모달 셋 · 예약 일시 / #353 B 원내 현황 · 시술실 관리 (Playwright)

너는 **day `qa` 워커**다. 먼저 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/qa/role.md`(+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`). 너는 앞 맥락이 없다.

대상: **로컬 스택 `http://127.0.0.1:11440`**(코디가 띄움 · 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` 미커밋 코드 · KOS DEMO 지점 연결 · worker 동기화 켜짐). **스택 시작 · 멈춤 · 코드 · 문서 수정 금지.** 다른 포트 스택 금지.
- 로그인 = `/Users/kknaks/.config/day/dev-login.local.json` 의 `email` · `password`(KOS 데모 직원 계정 · 값 출력 · 복사 금지 · 스크립트에서 파일을 읽어 써라).
- 로컬 DB(SELECT 만): 포트 11442 · DB `day` · 스키마 `day_dev` · 접속 값은 `deploy/local.env` 의 `DATABASE_URL`(출력 금지).

## 기준
- 범위 표 `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/_RESUME.md` §2(A1 ~ A6 · B1 ~ B4)
- Issue 완료 조건: `gh issue view 352 -R MediSolveAIDev/CENTURION_DAY` · `353`
- SPEC(mediness#987): `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec/products/day/20-spec/` spec-007 고침 21 · 011 고침 5 · 010 ⑥
- 사용자 버그 스크린샷(고쳐졌는지 비교): 같은 폴더 `shots/01 ~ 09.png`
- 검수 리포트(조심할 자리): 같은 폴더 `review-code-1-report.md` · `code-fix-1-fe-report.md`

## 시나리오 (각 PASS / FAIL · 스크린샷 · 사용자 스샷과 같은 각도)
1. **A1 · A3 · A4 ① 예약 카드 모달 [고객 정보 수정]** — 외국인 고객 1 · 내국인 고객 1 · 단계 둘 이상(예약 · 접수 등 있는 대로): 보기 `성명(여권)/발음` · `이름/발음` 줄(빈 발음 「—」) · 수정 두 칸 줄 네 줄(성명/발음 · 연락처 · SNS · 생년월일/성별)의 **오른쪽 칸 시작선 x 좌표 같음**(boundingBox 수치 표) · 칸 안 글자 시작 x 같음 · 성명 칸 안 잘림. **[저장] 누르지 마라** — 단 아래 7번만 예외.
2. **A2 국가번호 목록** — ① 수정 칸 국가번호 열기: 「+82 대한민국」 「+886 대만」 한 줄(항목 높이 같음 수치). **공용 콤보 쓰는 화면 전부** 열어 캡처: 예약 등록 창(국가번호 · SNS · 그룹 · 시간 · 유입 · 원장 · 귀가희망 · 통역 · 국적) · 고객 목록 · 고객 필터(시술 · 담당의 — **제자리 목록은 꺾임 허용**) · 고객 정보 편집 · 직원 설정 · 구매 창 · 시술실 관리 사이드 · 화면 오른쪽 끝 넘침 · 가로 스크롤 0.
3. **A3 · A4 ② 예약 등록 창 신규 고객 입력** · **③ 고객 차트 기본 정보 수정** — 같은 기준(반반 · 들여쓰기 · 발음 칸). **등록 누르지 마라.**
4. **A5** — 예약 일시 = `YYYY.MM.DD HH:MM`(끝 시각 없음) 단계 둘 이상.
5. **A6** — 생년월일 빈 칸 안내 글자 다 보임(「YYYY.MM.DD」).
6. **B1** — 원내 현황 방 칸 붙은 직원 배지 = 그 직원 직무 이름(DB SELECT 로 직무 대조) · 방 상세 시술 섹션도 · 직무 없는 직원은 이름만(있으면).
7. **A4 저장 실물 1회** — 시험 고객 「남궁두나(시험)」(DAY customer id 앞 `6b0d233a` — 없으면 이름에 (시험) 붙은 고객) 예약이 로컬에 있으면 발음 넣고 저장 → 반영(SSE) → 보기 줄 값 → **원래 값으로 다시 저장**. 없으면 「데이터 없음」으로 두고 건너뜀. 다른 고객 저장 금지.
8. **B3 원내 현황 깜빡임** — 5분 이상 열어 두고: 받은 신호 수 · 실제 도면 교체 수(MutationObserver 로 `.day-hb-plan` 노드 교체 · 방 칸 replaceWith 수) · 같은 판 신호 = 교체 0 · n분 글자가 1분마다 흐름(F1 고침 확인 — 부분 교체된 칸 포함) · 사이드 스크롤 유지 · 매 신호 직후 50ms 간격 스크린샷 3장으로 흩어진 그림 없음.
9. **B4 시술실 관리** — 같은 구역 방 누르기 · 사이드바 탭 = 도면 노드 그대로(`===`) · 줌 · 스크롤 유지 · 「방 추가」 이름 칸 커서(autofocus) · 구역 탭 = 번쩍임 없음(50ms 캡처). **저장 누르지 마라.**
10. 콘솔 오류 · 네트워크 4xx/5xx 0(있으면 그대로).

## 하지 말 것
코드 · 문서 수정 · 커밋 · 7번 밖 저장 · 예약 만들기 · 옮기기 · 취소 · 스택 건드리기 · 비밀값 · 실명 출력(고객 이름은 「시험」 고객만 · id 앞 8자).

## 산출물
- 스크린샷: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/qa-1/`(시나리오 번호 이름)
- 리포트: 같은 폴더 `qa-1-report.md` — 맨 위 표(시나리오 × PASS/FAIL · 스크린샷 · 비고) · 사용자 버그 1 ~ 8 각각 「고쳐졌나」 한 줄 · FAIL 은 재현 절차 + (보이면) 원인 file:line.

## 8. 검증

```
시나리오별 PASS/FAIL 표 · 브라우저 실물 스크린샷 · FAIL 재현 절차 · 키/토큰/실명 0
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
  --subject "qa 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 \
  --text "[worker_done] qa 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[질문] qa: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
