# [planner · 마감 2] Delivery #306 · #307 · #308 · #309 재결속 + 닫기 (머지된 main 기준)

같은 터미널 · 같은 맥락. 먼저 읽어라: 같은 폴더 `delivery-1-report.md`(key · version · digest · 생성기 `delivery/`) · 지난 같은 마감 방식 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/_archive/day/day-reservations-fix/planner-delivery-close-instructions.md` · 그 폴더 `delivery-close-report.md`.

상태(코디가 채움): SPEC PR mediness#974 **main 머지** `f62c58abd42db8f0d65763af8128329c34770245`. Code PR CENTURION_DAY **#311**(dev 스쿼시 `712eecd239754592f7fb2567b2c89d44ec5c5402` · #306 ~ #309 본체) · **#312**(dev 스쿼시 `eeca53012b3a2e6fb57ac490a25ae1fcdb9139a9` · 2루프 L2 · L3) · 핫픽스 **#310**(`48f224c39576824dff40343cb21c478619df11e5`). migration 없음(DB head 0033 그대로). 문서 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec` 는 새 브랜치 `kknaksss/day-reservations-fix2-close`(origin/main `f62c58abd42db8f0d65763af8128329c34770245` 위).

1. `mediness start-delivery` 로 #306 ~ #309 를 같은 key · version+1 로 재결속 — **baseline = 머지된 origin/main `f62c58abd42db8f0d65763af8128329c34770245`** · 「계약 원천 = 미머지 PR」 줄 떼기 · `spec-baseline:pending` 떼기 · scope_delta = 코드 검수 · QA · 2루프로 바뀐 계약 요약(F2 표 카드 먼저 넘김 · `pending_action` · W5 `dial_nations` · L2 동행 하위 메뉴(#306 또는 맞는 묶음) · L3 원내 현황 카드 이동 · 유입 FUNNEL). `--plan` → `--apply`. 재승인 요구되면 **승인 receipt 적용**(사용자가 이 작업 전체 마감 승인 — 12-01 「우리꺼 마감하자! 개념 스펙 이슈 등 다 마감 하자」 · 보고에 「재승인 적용」 명시). 규칙이 막으면 우회 말고 출력 그대로 보고.
2. `review-delivery`(merged · code_pr 311(+ 312 는 L2 · L3 가 든 묶음에) · 각 head · merge sha) `--plan` → `--apply` → `implementation:conformant` · **Issue 닫기**(하네스 명령 있으면 그것 · 없으면 `gh issue close` + 코멘트 「CENTURION_DAY#311 dev 머지 `712eecd2`(+ #312 `eeca5301`) · SPEC mediness#974 `f62c58ab` · 12 여권 국적은 제외(사용자 정책 확인 뒤)」).
3. `products/day/30-work.md` Spec Coverage = #306 ~ #309 · Code PR #311 · #312 · `in_dev` · log 한 줄 · lint `--strict` products/day ERROR 0 · **커밋 · push 해도 됨**(이 새 브랜치 · PR 은 코디).

보고 같은 폴더 `planner-delivery-close-report.md` — Issue 마다 version · digest · 상태 · 라벨 · 30-work 바뀐 줄 · 커밋 sha. 완료 보고 두 명령(subject 「planner 완료: Delivery 마감」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448` — preamble 우선).
