# backend 고침 11 — 칸 스냅샷
- `backend/tests/day/test_column_snapshot.py`: 0050 블록에 `COLUMNS["work_shift_type"] += ("is_active", "short_label")`(사용자 피드백 2 F6) 한 줄 더함(파일 머리 규칙: 칸을 바꾸면 스냅샷도 같이).
- 검증: `scripts/test.sh --workers 1 backend/tests/day/test_column_snapshot.py` → **129 passed**(파일 전체 = 모든 표 — 다른 표에 빠진 칸 없음). ruff · format 통과. 스택 손 안 댐.
