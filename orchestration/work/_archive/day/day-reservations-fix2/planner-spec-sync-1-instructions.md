# [planner · 마감 1] spec-sync — 코드 · QA · 2루프에서 정한 것을 SPEC 에 (PR mediness#974)

같은 SPEC 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec`(브랜치 `kknaksss/day-reservations-fix2-spec` · PR #974 · draft). 사용자 「우리꺼 마감하자! 개념 스펙 이슈 등 다 마감 하자」(12-01). **먼저 `origin/main` 위로 rebase**(지금 1 커밋 뒤 · 문서 아님 `briefings/`), 고친 뒤 **커밋 · push 해서 #974 에 얹어라**(머지는 코디).

코드 = CENTURION_DAY dev 머지 셋: **#311 `712eecd2`**(Delivery #306 ~ #309 본체) · **#312 `eeca5301`**(2루프 L2 · L3) · 핫픽스 **#310 `48f224c3`**(유입 `funnel.category = "FUNNEL"`). 코드 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2`(= origin/dev `eeca5301` · 읽기만).

## 반영할 것

근거 폴더 = `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/`

1. **2루프 L2 — 우클릭 [동행 추가] 하위 메뉴**(`loop2-feedback.md` L2 · `code-loop2-1-contract.md` · `code-loop2-1-*-report.md`): 우클릭 [동행 추가] → 한 단계 더 나온 하위 메뉴에 후보 체크박스(같은 그룹 ∧ 같은 시작 ∧ 안 닫힘 · 지금 묶인 사람 체크) → 저장 = 모달과 같은 `PUT /reservations/companions/group`(묶음 통째) · 글자 = 모달 「동행」 줄 글자 그대로 · 모달 동행 줄 그대로(D45 유지) · `GET /reservations/visits/{visit_id}/companions` 조각 · 권한 `reservation.companion`. SPEC-006 / 007 해당 절(우클릭 메뉴 · 동행).
2. **2루프 L3 — 「원내 현황」 카드 누르기 = 표 그 카드로 이동**(앞 규칙 「카드 누르기 = 동작 없음」 뒤집음 — 이력 남기고): 표를 그 카드로 스크롤(가운데) + 잠깐 강조(선택 강조 꼴) · 다른 날짜면 오늘로 바꾼 뒤 · 상세 모달 안 엶 · 필터로 숨은 카드면 이동 안 함(글자 없음). 실제 동작은 #312 코드(`day.js`)로 확인하고 다르면 코드 기준.
3. **핫픽스 #310**: KOS 예약 쓰기 유입 `funnel.category` = KOS CodeCategory `"FUNNEL"`(빈 값이면 KOS 웹 예약 목록이 깨짐 · `be-kos-ui-crash-1-report.md`) — 예약 쓰기 본문 절에 한 줄.
4. **코드 검수 · QA 에서 정한 것**: `_RESUME.md` §2 「코드 검수 1 FAIL → 코디 결정」 행(F2 표 카드도 먼저 넘김 · `pending_action` · W1 409 공용 · W2 · W5 서버 `dial_nations` 쌍 …) · `code-fix-*-report.md` · `qa-1-report.md` · `qa-2-report.md` 중 SPEC 과 다르게 된 곳 — **코드 file:line 근거로 한 줄씩**, 지어내지 마라.
5. **알고 감 / 다음 작업 OQ 로 남김**(열린 채 · 근거 경로 붙여): ⓐ 409(반영 대기 잠금) 화면 신호 없음(`loop2-feedback.md` L1) ⓑ 20:00 이후 [+] vs 등록 창 시간 목록 19:45 끝 ⓒ 외국인 초진 웹 신분확인 경로 없음(여권 스캔 = 앱만 · `qa-1-report.md`) ⓓ 12 여권 스캔 국적 덮어쓰기(HKSAR MRZ = CHN · 사용자 여권 정책 확인 중) ⓔ 기존 외국인 고객 신분확인 = 마이그레이션 때 KOS 여권 사진. 이미 있는 확인 안 됨 OQ(D50 · D54 · D64)는 그대로.
6. log 한 줄 · `python3 scripts/lint-pipeline.py --strict` products/day ERROR 0.

## 금지
결정 다시 열기 · 화면 문구 짓기 · 코드 · PR 머지 · draft 해제(코디).

## 보고
같은 폴더 `planner-spec-sync-1-report.md` — 고친 줄(파일:줄) · 남긴 OQ · 커밋 sha · lint. 완료 보고 두 명령(subject 「planner 완료: spec-sync」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448` — preamble 우선).
