# 오늘 저녁(12-09) 배포 런북 — #354 (A · B · C 근무표 · D 문진) + 명동점 도면 + 12월 근무표

배포 명령 · 시각은 사용자 지시 때. 아래는 순서와 확인 숫자.

## 0. 배포 전
- [ ] 로컬 `./scripts/check.sh` exit 0(CI 고침 1 뒤) → force-with-lease push → PR #354 CI 초록 → 머지(스쿼시)
- prod alembic 지금 = `0040` → 이번 배포가 `0041 ~ 0047` 을 한 번에 올림(0041 room_type · … · 0045 통역 · 0046 직무 권한(#356) · 0047 근무표). 마이그레이션 순서 = 기존 prod 절차(migrate-prod 워크플로)

## 1. dev
- [ ] dev 배포 → 화면 확인(예약 카드 모달 · 원내 현황 · 시술실 관리 · /q 문진)
- [ ] dev 데모 근무표: `scripts/seed_demo_roster.py` → JSON(레포 밖) → dev api 컨테이너 `python -m runtime.staff_roster --hospital <dev 데모 병원> --file /dev/stdin --dry-run` → 실행 → 원내 현황 명단 = 오늘 근무자

## 2. prod 배포 뒤
### 2-1 명동점 도면(`~/.config/day/reference/2026-12-09-myeongdong-rooms/` · 코디가 스크립트 읽음 — DAY 전용 칸 DB 직접 · KOS 쓰기 없음 · event_log 없음)
- [ ] `ssh -f -N day-db` · prod `alembic_version` ≥ 0041(0047 이면 OK — 스크립트는 문자열 비교 `ver < "0041"`)
- [ ] `python3 2_apply_prod.py`(dry-run) 기대: 「방 28 · 도면 놓임 18 · 타입 있음 18 · 정원 합 20」 · 「건너뜀 B 10 · dev 에만 5」 · 새 룸 타입 「시술실」 1 · prod 에 없는 직무(상담총괄실장 · 관리자) 빠짐 알림
- [ ] 맞으면 `--apply` → prod 원내 현황 도면에 A쪽 18 방
- 우리 0046 · 0047 은 room · zone · room_type 을 건드리지 않음(확인) — 스크립트 그대로 됨

### 2-2 명동점 12월 실 근무표(`docs/development/deployment.md` 「근무표 넣기 (prod)」)
- [ ] VM 에서 `jq -s '.[0] * .[1]' <myeongdong-schedule-2026-12.json> <myeongdong-staff-map-2026-12.json> > merged.json`(레포 밖 · 쓰고 지움)
- [ ] `docker compose -p day-prod … exec -T api python -m runtime.staff_roster --hospital aee75011-20df-4e4e-94bf-c2bf98d75aff --file /dev/stdin --dry-run < merged.json` 기대: 넣을 521 · 못 찾은 직원 0 · 확인 필요 0
- [ ] `--dry-run` 빼고 실행 → merged.json 지움 → prod 원내 현황 직원 탭 = 오늘 근무자만
- 순서: 2-1 · 2-2 서로 무관(어느 쪽 먼저도 됨)

## 3. 마감
- [ ] dev · prod 화면 사용자 보고 · KOS local 로그인 자리 확인 · 스펙 PR #987 처분(Delivery 마감 때)

## 4. 롤백 계획 (prod)

**되돌릴 곳** = 지금 prod `639801eff1a6cd4a7a6b760bc109d76fd3d9323d`(alembic 0040 · VM 이력에 있음).

**방법(기본)** = 이미지만 되돌림 — `rollback.yaml` · ref `prod` · environment `prod` · commit_sha 위 값:
`gh workflow run rollback.yaml --repo MediSolveAIDev/CENTURION_DAY --ref prod -f environment=prod -f commit_sha=639801eff1a6cd4a7a6b760bc109d76fd3d9323d`
→ 승인(prod Environment) → `https://day.medisolveai.com/health/ready` 200 · 시술 현황 화면 확인.
- 워크플로는 migration 을 되돌리지 않는다(forward-only). DB 는 0047 그대로 둔다.
- **옛 코드가 0047 DB 에서 도는지 확인함**(0041 ~ 0047 전부 덧붙이기만): 새 표(room_type · room_type_job_role · staff_away · interpreter_language · work_shift_type · staff_work_day) · 새 칸 = NULL 허용 또는 server_default(room 도면 칸 · staff.interpreting_languages `'{}'` · hospital.prescriptions_checked_at · visit 통역 · 희망시술) · 지운 칸 · 이름 바꾼 칸 0 → 옛 코드는 새 표 · 칸을 모르고 지나감.
- **되돌려도 남는 것**: 0046 이 모든 활성 직무에 권한 12개를 최고 단계로 넣은 행(`job_role_permission`) — 옛 코드가 이 표를 읽으면 권한이 넓어진 채로 보인다(필요하면 그 행만 SQL 로 지움 · 0046 downgrade 참고). 도면 · 근무표 행은 옛 코드가 안 읽어 영향 없음.
- 브랜치 머리는 안 되돌림 — 다음 prod push 가 다시 최신을 올린다(고친 뒤 새 SHA 로).

**롤백 판단 기준**(배포 뒤 10분 감시): health 실패 · 시술 현황 · 로그인 · KOS 동기화(worker · listener 로그) 오류 · 원장 호출 알림 안 옴 · 문진 /q 제출 실패.

**스크립트만 잘못됐을 때(코드는 그대로)**
- 도면: 다시 넣기(`2_apply_prod.py --apply`) · 되돌리려면 room 도면 칸 · room_type_id 를 NULL 로(SQL · DAY 전용 칸 · KOS 없음).
- 근무표: 같은 명령 다시(그 달 import 행 교체) · 빼려면 그 달 `source=import` 행 soft delete(SQL) → 원내 현황 = 전원으로 돌아감.

**마지막 수단** = Azure PostgreSQL 시점 복원(PITR · 배포 직전 시각) — 그 뒤 쓴 운영 데이터가 사라지므로 사용자 결정으로만.
