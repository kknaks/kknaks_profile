# [planner] 고침 3 — 검수 3 FAIL V1 · WARN V2 ~ V5

같은 워크트리 · 같은 규칙. 근거 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/review-doc-3-report.md`.

- **V1**: 리포트 고칠 방향 그대로 — 002 규칙 31 에 개정 ㉟ 한 줄(이력 · DAY 값은 `confirmed` 때 · 4xx 면 저장 안 됨 · 반영 대기 중 같은 방문 저장 = 409 `conflict` · 정본 000 §2.2.5 · 보관 위치 OQ-W-6) · 충돌 판정 ⓐ ⓑ 는 그대로 · 규칙 32 ① 긋기 · OQ-84 기본값 「최근 저장 = 확인 시각 · 실패 = 저장 안 됨(요청 안 = 응답 · 6초 뒤 = SSE)」.
- **V3**: 002 · 007 · 006 · 003 의 OQ 표에서 「재전송」 · 「§3 재전송 · 실패」 · 「다시 보냄」을 기본값으로 가리키는 줄을 grep 해 같은 방식으로 고쳐라(수를 보고).
- **V2**: 009 `:189` · 008 `:821` OpenAPI 행의 409 목록에 `reservation_not_linked` 추가.
- **V4**: 코드 이름은 `reservation_not_linked` 하나로 두고, 000 §2.2.5 ⑥ · 008 설명에 「대상(고객 · 예약)이 KOS 와 연결되지 않음」으로 뜻을 적는다(이름 늘리지 않음 · 코디 결정).
- **V5**: 003 `:161 · 1338` [다시 시도] 긋기.

lint --strict products/day ERROR 0. 보고 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/planner-fix-3-report.md`. 완료 보고는 처음 브리프 §9 두 채널 그대로.
