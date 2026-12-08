# [backend] 3차 — 최신 origin/dev 로 리베이스 · 마이그레이션 번호 이어 붙이기 · PR #337 갱신

같은 워크트리 · 브랜치 `kknaksss/day-db-lock-fix`(커밋 `1c04335f` 하나 · PR #337 → dev).

1. `git fetch origin` → `git rebase origin/dev`(지금 `ec663a8b`). 충돌은 우리 변경 뜻을 지키며 푼다(dev 쪽 변경 덮어쓰지 말 것).
2. **마이그레이션**: dev 에 `0041_room_type` → `0042_staff_away` → `0043_staff_languages` 가 있다. 우리 `0041_prescriptions_checked` 를 **`0044_prescriptions_checked`**(파일명 `20261208_0044_prescriptions_checked.py` · `down_revision = "0043_staff_languages"`)로 바꾸고, alembic HEAD 시험 · `test_column_snapshot` 등 번호를 쓰는 곳을 맞춘다. head 하나인지 확인.
3. 정형검증 source-map hash 가 dev 변경과 겹쳐 다시 drift 나면 같은 방식으로 갱신(허락 유지 · dev 의 `d8bef693 refresh chart checks` 와 충돌 주의).
4. 검증: `scripts/check.sh` 전체 · 새 시험 · alembic upgrade head 로컬 · 정형 평가 accepted.
5. **커밋은 리베이스된 하나로 두고 `git push --force-with-lease`** 까지 해라(이번만 허락 — PR 브랜치 갱신). PR 생성 · 머지는 하지 마라.

보고 `be-3-report.md`(충돌 목록 · 해결 · 검증 수치) · 완료는 preamble 의 worker_done 방식(두 명령).
