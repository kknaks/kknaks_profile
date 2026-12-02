# [planner] 고침 2 — 검수 2 FAIL(F3 잔존 R1 · R2) · WARN(R3 · R4 · N1 ~ N5)

같은 워크트리 · 같은 규칙(커밋 금지 · allowed_paths `products/day/`). 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/review-doc-2-report.md` — 표의 「고칠 방향」 그대로 + 코디 결정:

- **R1 · R2 · R3 · R4 · N4 · N5**: 리포트 고칠 방향 그대로(줄 긋기 · 가리키기).
- **N1**: ext 검사 순서를 000 §2.2.5 에 한 번 적고 008 · 009 가 가리키게 — 순서 = 008 꼴(… 400 본문 → 409 `conflict` → 409 `staff_login_required` → 202).
- **N2**: 「연결 있는 병원인데 방문 · 고객 KOS id 없음」은 새 코드 **`reservation_not_linked`**(409) — `conflict` 는 F1 뜻(반영 대기)만. 글자는 OQ-P6 그대로.
- **N3**: 006 개정 ⑱ 에 「반영 대기 중 같은 날짜 공지 저장 = 409 `conflict`(000 §2.2.5)」 한 줄 + 000 `:310` 가리키는 목록에 006 추가.
- **패턴 밖 낱말 직접 다시 확인**: 리포트 §2 표의 「다시 시도」 · 「KOS 삭제 안 됨」 · 「사진 다시 올리기」 · 「보내지 못했습니다」 · 「kos_failed」 를 `products/day/20-spec/` 에서 grep 해 옛 계약으로 살아 있는 줄이 0 인지 보고(남기는 줄은 이유 한 마디).

검증 lint --strict products/day ERROR 0. 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/planner-fix-2-report.md`(고친 줄 · grep 수). 완료 보고는 처음 브리프 §9 두 채널 그대로.
