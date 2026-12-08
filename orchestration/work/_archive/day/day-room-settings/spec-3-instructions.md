# planner 3차 — SPEC-010 재검수 N1 · N2 · 참고 반영

워크트리 그대로 · 커밋 금지. 읽기: `review-doc-2-report.md` §2(같은 폴더) · `_RESUME.md` §2 「W2 ~ W10 처분」 행(W3 문장이 바뀜).

- **N1**: 리포트의 첫 갈래로 간다 — R1 · Z1 발송 함수는 만들기 2xx 뒤 순서 바꾸기가 실패해도 예외를 내지 않고 만들기 응답(`data`) + `reorderFailed: true` 를 돌려준다(행 `sent` · 새 KOS id 는 `confirm.sent`). 확인 조건 010:171 · 174 에 「`reorderFailed` 면 순서는 보지 않음」. 케이스 010:240 = 확인 함수가 순서를 보지 않고 확인 → `confirmed`(순서 = KOS 값 · 맨 앞) · 다시 누르게 하지 않음. 만들기 자체 4xx = `failed` · 5xx · 시간 초과 = `unknown`(지금 그대로). OQ-RS-5 기본값 · 010:179 도 같은 말로.
- **N2**: spec-007:529 조건에 「지운 타입(`room_type.deleted_at`)」 추가(리포트 문장대로).
- **참고**: 20-spec.md:116 「RS-1 ~ RS-18」 + OQ 표 위 「OQ-RS-17 결번(W1 결정으로 닫힘)」 한 줄.
- lint `--strict` products/day ERROR 0 · 고친 자리 표 · 보고는 처음 브리프 §9 두 명령(subject 「planner 3차 완료: SPEC-010 N1 · N2」).
