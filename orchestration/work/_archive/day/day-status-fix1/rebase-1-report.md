# day-status-fix1 rebase 1 — origin/dev f27c7fe0 위로

## 상태: done (push 안 함 — 코디 force-with-lease)

| | 전 | 후 |
|---|---|---|
| base | 4a507d0c | **f27c7fe0**(origin/dev · #356 직무 권한 표 등 5 커밋) |
| A · B | bb877843 | **803b323f** `fix(web): 고객 정보 모달 셋 · 예약 일시 시작만 · 원내 현황 직무 배지 · 도면 깜빡임` |
| C | af540861 | **9e510895** `feat(staff): 근무표(staff_work_day) · …` |

두 커밋 그대로(메시지 · 작성자 같음 · 스쿼시 없음). 워킹 트리 깨끗.

## 충돌 · 처리 (dev 쪽 살리고 우리 변경 얹음)

| 파일 | 결과 | 처리 |
|---|---|---|
| `templates/partials/customer_info_editor.html` | 충돌 | dev `{% if can_view_phone %}`(연락처 권한일 때만 국가번호/휴대폰 줄) 유지 + 우리 `cc-profile-pair--half`(A3 반반) 두 줄에 적용 |
| `static/day.css`(생성물) | 충돌 | 손으로 합치지 않음 — 합쳐진 `styles/app.css` 로 `scripts/build-css.sh` 다시 빌드(238.1KB · tailwind 4.3.4 · medikit 1.4.0) |
| `tests/migrations/test_alembic.py` | 충돌 | `HEAD = "0047_staff_work_day"` |
| `styles/app.css` · `static/day.js` · `templates/partials/reservations_detail.html` · `services/reservation_detail.py` · `services/reservation_customer.py` | 자동 병합 | 뜻 확인: dev = 권한 판정을 `customer_permissions.access_for(viewer)` 로 옮기고 `can_view_contact` 함수 삭제 · 저장에 `can_edit_reservation_customer` 검사 · 연락처 권한 없으면 dial/phone/SNS 칸 버림. 우리 = 보기 값 · 수정 값 `name_pronunciation` · 허용 칸 · `profile_patch` 발음 갈래 — 겹침 없음(발음은 연락처 권한과 무관하게 받음 · 저장 권한은 dev 검사가 먼저) |

## migration 번호 0047
- `git mv` → `backend/migrations/versions/20261209_0047_staff_work_day.py` · revision `0047_staff_work_day` · down_revision `0046_open_initial_role_grants`(dev 0046).
- 갱신: `test_alembic.py` HEAD · `test_staff_work_day_migration.py`(BEFORE = dev 0046 · AFTER = 0047 · 시험 이름) · `test_staff_roster_rules.py`(migration 파일 경로) · 주석 4곳(policies · services · test_models · 시험 머리말).

## rebase 로 생긴 시험 고침 1 (A 커밋에 fixup)
- `backend/tests/day/web/test_day_status_fix1_screen.py` `test_A3_고객_차트_편집_…` — 템플릿을 직접 그릴 때 dev 가 새로 요구하는 `can_view_phone` 을 안 넘겨 연락처 줄이 안 그려짐(반반 3 → 2). 렌더 인자에 `can_view_phone=True` 한 줄(동작 변경 없음 · 시험 입력만). frontend 파일이지만 rebase 결과라 고침 — `git commit --fixup` + autosquash 로 803b323f 에 넣음(메시지 그대로).

## 검증 (1회 · 격리 인프라 · 로컬 스택 안 씀)
| 묶음 | 결과 |
|---|---|
| `scripts/test.sh` — 우리 A · B · C 시험 전부 + dev 가 바꾼 시험 전부 + 충돌 파일 시험(reservation_fix3_detail · fix3_flow · reservation_detail/book/fix3 screen · hospital_board · room_settings screen · day_status_fix1 screen) + `tests/architecture` 전부 + migration(alembic head · check · 0047 up/down) | **917 passed · 1 failed** → 위 시험 고침 뒤 그 파일 **20 passed** |
| `ruff check backend scripts` · `ruff format --check`(1080) | **0** |
| `mypy backend/day`(레포 설정) | **Success · 489 files** |
| `npm --prefix scripts/frontend run check` | **220 pass · 0 fail** |

- 참고(무관 · dev 그대로): 루트에서 범위 없이 `ruff check` 하면 `app/android/play_upload.py` 19건 — 검사 범위(`backend` · `scripts`) 밖 · dev 와 같은 파일.
- 최종 트리 = 시험한 트리 + 위 시험 한 줄(`git diff 26454407 HEAD` = 그 1줄).
