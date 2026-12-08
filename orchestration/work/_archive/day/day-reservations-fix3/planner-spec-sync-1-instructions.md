# [planner · 마감 1] spec-sync — 코드 · 검수 · dev E2E 고침 6 · 7 에서 정한 것을 SPEC 에 (PR mediness#981)

같은 SPEC 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec`(브랜치 `kknaksss/day-reservations-fix3-spec` · PR #981 · draft). 사용자 12-08 「마감 처리하자 · 이슈 다 닫고 회고 개념 스펙 정리 다 해서 머지」.

**먼저 `origin/main`(`1635bf85` · 10 커밋 앞) 위로 rebase.** ⚠ main 에 **DAY-SPEC-000 개정 ⑬ · 002 개정 ㊵**(#984 · 처방 확인 · 동기화 쓰기 규칙)이 먼저 들어갔다 — 우리 000 「개정 ⑬」은 번호가 겹친다 → **우리 것을 다음 번호(⑭)로** 바꾸고 이 번호를 가리키는 곳(007 · 003 · 008 · 20-spec · log · 10-decision) 전부 고침. 충돌은 main 쪽 살리고 우리 것 얹기. 고친 뒤 **커밋 · push 해서 #981 에 얹어라**(머지 · draft 해제는 코디).

코드 = CENTURION_DAY dev 머지 둘: **#345 `3be71269`**(본체 · 고침 1 ~ 5) · **#346 `c7fbba19`**(고침 6 · 7 · CI 고정본). 코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix3`(지금 detached `origin/dev` `c7fbba19` · 읽기만).

## 반영할 것 — 근거 폴더 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/`

1. **고침 6** (`fix-6-instructions.md` · `code-1-be-report.md` · `code-1-fe-report.md` 「고침 6」): [예약 변경] 창 **유입 경로(`funnel_id`) · 예약 메모(`memo`)** 고침 · KOS W4 `funnel` · `reservationMemo`(바뀐 칸만 · 키 없음 = 그대로 · 유입 「선택」 = 안 바꿈 · 메모 빈 값 = 비움 · 목록 밖 400) · KOS DEMO 실물 5건 O — 앞 결정 「유입 · 메모 = 보기만」(OQ-D79 표) 뒤집음(이력 남기고).
2. **고침 7** (`fix-7-instructions.md` 표 F1 ~ F10 · 각 리포트 「고침 7」 · 시안 아티팩트 「고침 7」 탭 `design/fix3-review.html` G1 ~ G6 · H1 ~ H8):
   - F1 상세 지정원장 = 보기만 · `POST …/doctor` 입구 없앰(U-4 · W16 뒤집음)
   - F2 진행 줄 없앰 → 문진 = 초진 문진 줄(대기 · 남은 시간 / 입력 중 / 제출됨) · 여권 = 신분확인 줄(여는 중 / 스캔 중 + [취소]) · 시간 지남 = 처음 상태(「시간이 지났어요」 없앰) · 보기 값 `detail.questionnaire_request` · `detail.scan_request` · 앱 `questionnaireRequest` · `scanRequest`
   - F3 고객 정보 수정 셀렉트 = DS 콤보 · F4 연락처 처음 값 국가별 묶음 · F5 SNS 계정 없으면 종류 null · F6 생년월일 DS 달력 + 머리 클릭 = 연도 → 월 → 일(칸 바로 아래 · 왼쪽 끝)
   - F8 [예약 변경] 시간 = 지금 예약 시각(그룹 칸 비면 자원 열 · 목록 밖이면 그 시각 한 줄)
   - F9 [예약 변경] 저장 · 끌어 옮기기 = 담당자 = 누른 직원(KOS W4 `reservationAssignee` · 같으면 안 보냄 · 실물 O)
   - F10 [상담사] 팝오버 = 방 고르기 꼴(`day-opt`)
3. **코드 검수 · rebase 에서 정한 것**(`_RESUME.md` §2 행 · `review-code-1/2/3-report.md` · 각 리포트 「고침 1 ~ 4」): 반영 대기 중 [고객 정보 수정] = disabled(`customer_pending`) · 수정 중 SSE 다시 받기 안 함 · 「바뀐 칸만」 정규화 비교 · 원값 먼저 · 안 바뀐 값 검사 건너뜀(연락처 · 귀가희망시각 · SNS) · **SNS = 연락처 권한(`can_view_phone`)일 때만**(rebase 때 dev 연락처 가림과 맞춤) · 동기화가 새 칸 안 덮음 · [예약 변경] DAY 칸만 바뀌면 `reservation_changed` + `display_changed` 신호 · KOS 귀가희망시각 비움 = 빈 글(null 은 KOS 가 버림) — SPEC 과 다르게 된 곳만 **코드 file:line 근거로 한 줄씩**, 지어내지 마라.
4. **남은 OQ**(열린 채 · 근거): OQ-D82 앞날 바닥 줄 비움 · OQ-A96 앱 회색 값 · D83 내국인 이름 = 고객 차트 · 지난 날짜 예약(막힘 유지 · KOS 실물 필요) — 사용자 「다 그대로」(12-08). 다른 기존 OQ 는 그대로.
5. log 한 줄(#345 · #346) · `20-spec.md` · `python3 scripts/lint-pipeline.py --strict` products/day ERROR 0.

## 금지
결정 다시 열기 · 화면 문구 짓기 · 코드 · PR 머지 · draft 해제.

## 보고
같은 폴더 `planner-spec-sync-1-report.md` — rebase 결과(번호 바꾼 곳) · 고친 줄(파일:줄) · 남긴 OQ · 커밋 sha · lint. 끝나면:
`orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] planner spec-sync 완료 — <한 줄>" --enter`
