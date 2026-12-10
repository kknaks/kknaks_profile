# [planner] 개정 2 검수 고침(review-doc-2 W1 ~ W4) — 코디 결정 · 사용자 위임

같은 터미널 · 같은 워크트리 · 같은 PR #987. 근거 `review-doc-2-report.md`.

- **W1 칸 둘 지금 넣음**(사용자 목표 「다음 주 UI 가 테이블을 바꾸지 않고 쓴다」): `work_shift_type.aliases`(text[] · NOT NULL · 기본 `{}` · 같이 읽는 표기 · 같은 병원 안 이름 · 표기 겹침 금지는 다음 주 UI 쓰기 규칙 — 이번엔 기본 행만) · `is_default`(bool · NOT NULL · 기본 false). 기본 행 처음 값 = 기획대로(오전 반차 「오전반차 · 오전반」 · 오후 반차 「오후반차 · 오후반」 · 오전 복지 반차 「오전복반」 · 오후 복지 반차 「오후복반」 · 대체 휴무 「대휴」 · 나머지 빈 목록 · is_default 전부 false). **넣기 명령 note 변환은 이 표기로 유형을 찾는다**(이름 · 표기와 글자가 같으면 그 유형 — 변환 표와 결과 같아야 함). OQ-00-11 · `:1241` 문장 사실대로.
- **W2** `20-spec.md:49` 리뷰 문장대로.
- **W3** 유도 규칙 둘 받아들임(변환 밖 note = 종료 2 · manual 행 칸 건너뜀) · 시각 꼴 = `「H시[M분]~H시[M분]」(분 있어도 없어도)`.
- **W4** erd 관계 · 표 목록 리뷰 제안대로.
- Issue #355 본문 계약이 바뀌면(W1 칸) Delivery 갱신 · digest 바뀌면 새 승인 receipt 적용(위임).
lint 0 → 커밋 · push. 보고 `planner-fix-2-report.md` · 끝나면:
`orca orchestration send --to term_575e3f80-595d-481a-8578-87443433e0f3 --from <네 handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "planner 완료: 개정 2 고침" --body "<요약>"`
`orca terminal send --terminal term_575e3f80-595d-481a-8578-87443433e0f3 --text "[worker_done] planner 개정 2 고침 완료 — <한 줄>" --enter`
