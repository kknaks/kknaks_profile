# [planner · 마감 2] Delivery #315 · #316 · #317 재결속 + 닫기 (머지된 main 기준)

같은 터미널. 먼저 읽어라: 같은 폴더 `delivery-1-report.md`(key · version · digest · 생성기 `delivery/`) · 지난 같은 마감 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/_archive/day/day-reservations-fix2/planner-delivery-close-instructions.md` · `planner-delivery-close-report.md`.

상태(코디가 채움): SPEC PR mediness#977 **main 머지 `a41bcaec8354124f37a060363d6684ddc6592058`**. Code PR CENTURION_DAY **#318**(dev 스쿼시 **`03262824`** — #315 A 쓰기 원칙 · 큐 · #316 B ext · #317 C 펜차트 전부 한 PR). migration 0037 ~ 0040(dev 적용 확인). dev 배포 · dev 펜차트 백필 끝 · **prod 미배포(사용자 저녁)**. 문서 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` 는 새 브랜치 **`kknaksss/day-write-transaction-close`**(origin/main `a41bcaec` 위 — 코디가 바꿔 둠).

1. `mediness start-delivery` 로 #315 ~ #317 을 같은 key · version+1 로 재결속 — **baseline = 머지된 origin/main `a41bcaec`** · 「계약 원천 = 미머지 PR」 줄 · `spec-baseline:pending` 떼기 · scope_delta = 코드 검수 · QA · 레드팀 · prod 조사로 바뀐 계약 요약(spec-sync 1 ~ 5 리포트 · 고침 6 ~ 11 — 2xx 뒤 다시 읽기 일정 · 시스템 계정 공유 토큰 · 원장 호출 밀려남 `call_overtaken` · 오류 글자 OQ-W-5 · P3 키 병원+키 · 확정 스레드 목록(개정 ③ — 맞는 묶음에)). `--plan` → `--apply`. 재승인 요구되면 **승인 receipt 적용**(사용자 12-02 「이제 마감 처리하자」 · 보고에 「재승인 적용」 명시). 규칙이 막으면 우회 말고 출력 그대로 보고.
2. `review-delivery`(merged · code_pr 318 · head `3e773f94` · merge sha `03262824`) `--plan` → `--apply` → `implementation:conformant` · **Issue 닫기**(하네스 명령 있으면 그것 · 없으면 `gh issue close` + 코멘트 「CENTURION_DAY#318 dev 머지 `03262824` · SPEC mediness#977 `a41bcaec` · prod 배포 대기(펜차트 = 배포 뒤 명동점 `--stage pen_chart`)」).
3. `products/day/30-work.md` Spec Coverage = #315 ~ #317 · Code PR #318 · `in_dev` · log 한 줄 · lint `--strict` products/day ERROR 0 · **커밋 · push 해도 됨**(이 새 브랜치 · PR 은 코디).

보고 같은 폴더 `planner-delivery-close-report.md` — Issue 마다 version · digest · 상태 · 라벨 · 30-work 바뀐 줄 · 커밋 sha. 완료 보고 두 채널(subject 「planner 완료: Delivery 마감」).
