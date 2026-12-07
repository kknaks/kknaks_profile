# [backend] 9차 — 검수 5차 W6(재사용 대상 보내기 직전 확인)

같은 워크트리 · 미커밋 이어서(커밋 금지). 리포트 같은 폴더 `review-5-report.md` W6 「고칠 방향」 그대로:
- `hold_blocked` 에서 `want.sequence` 가 있으면 KOS 그 sequence 작업이 **있고 · 열려 있고 · 방이 없거나 이미 카드 방**인지 본다. 아니면 새 까닭 `target_changed` 로 지운다(실패 아님 · 다음 회차 ⓑ 가 지금 상태로).
- 시험: ⓐ 재사용 + KOS 그 「방 배정」 done → 방 넣기 안 나감 · [종료] 200 · ⓑ 재사용 + KOS 그 「방 배정」 다른 방 → 안 나감 · 만들기에 잇는 방 넣기(방금 만든 것)는 그대로 나감.
- 검증: 전수 grep(코드 이름 + 화면 글자) · **mypy 저장소 전체** · ruff · format · 관련 시험. 보고서 `be-9-report.md`. 완료 보고는 preamble 의 worker_done 방식(두 명령 · 코디handle `term_b54c6419-568c-4dd0-978d-7ba0c4ec0262`).
