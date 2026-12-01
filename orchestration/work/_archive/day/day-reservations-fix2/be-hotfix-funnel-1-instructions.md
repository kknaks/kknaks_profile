# [backend · 핫픽스] KOS 예약 유입 `category` 빈 값 → `"FUNNEL"` (prod 배포 전)

너는 **day `backend` 워커**다. 맥락이 없다고 생각하고 이 파일 + 같은 폴더 `be-kos-ui-crash-1-report.md` 「DAY 재발 막기 후보」만 따른다. 역할 문서 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/roles/day/backend/role.md`.

코드 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2`(branch `kknaksss/day-reservations-fix2` · `origin/dev` `7ed17b67` = 최신 · 변경 없음) — `AGENTS.md` 먼저. **커밋 · push · PR 은 코디 몫 — 하지 마라.**

## 왜 (사용자 승인 11-30 · 핫픽스 · 속도 우선)

DAY 가 예약 등록(`reserve` W3) · 변경(`update-reservation` W4 `with_memo_funnel`)에서 유입 `funnel.funnel.category` 를 늘 `""` 로 보낸다(`emr/kos/writes.py:289` `_funnel_body` · `services/reservation_write_base.py:228-234` 가 FUNNEL_CATEGORY 외부 id 를 찾지만 `emr/kos/mapper.py:272-283` 이 늘 None). KOS 는 `CODE_CATEGORY_UNSPECIFIED` 로 저장하고, 11-30 KOS 웹 번들이 그 행 하나로 **예약 목록 전체가 깨진다**. 오늘 prod 배포 전에 막는다.

## 할 것 (최소)

1. `_funnel_body` 의 `category` = KOS CodeCategory 상수 **`"FUNNEL"`**(유입 객체의 `category` 는 「코드 종류」 enum — KOS `get-codes FUNNEL` 15행 모두 `"FUNNEL"` · be-kos-ui-crash-1 근거 3). 상수는 `writes.py` 의 다른 KOS 상수 옆에 이름 붙여 둔다. W3 · W4 가 같은 함수를 쓰는지 확인(둘 다 고쳐져야 함).
2. `FunnelRefData.category`(FUNNEL_CATEGORY 외부 id)는 본문에 더는 싣지 않는다 — 칸 · 조회 자체를 지울지는 **최소 변경**: 본문에서만 빼고 조회 코드는 그대로 둬도 된다(지우면 닿는 테스트가 늘어남). 판단 근거를 보고에.
3. mapper 주석 「데모 응답에 카테고리 칸이 없다」는 사실과 다름 — 주석만 고친다(동작 변경 없음).
4. 테스트 = **건드린 부분만**: `_funnel_body` 단위(`category == "FUNNEL"` · 빈 값 아님) + 기존에 `_funnel_body` / reserve · update 본문을 단언하는 테스트 중 깨지는 것만 고침. `cd backend && uv run pytest -q <그 파일들>` · `uv run ruff check <만진 파일>` 각 1회.
5. 실물(데모 지점) 1회: 기존 시험 고객(`be-probe-1-report.md` 「만든 시험 데이터」 남궁하나(시험) — 이미 있는 데모 고객 · 예약 금지)으로 **앞날 예약 1건**을 DAY 본문 그대로(유입 하나 넣고) `reserve` → `get-schedule-detail` 유입 `category == "FUNNEL"` O/X → `get-schedule-list-items` 그 날 목록 UNSPECIFIED 0 → 그 예약 취소. 스크립트는 `/private/tmp/day-hotfix-funnel/`.

## 하지 말 것
범위 밖 수정 · migration · 커밋 · push · 로컬 스택 · dev 서버 · 사용자 포트 · prod · 다른 병원 키. 같은 워크트리를 나중에 묶음 A ~ D 가 쓴다 — 이번 판은 이 핫픽스 파일만.

## 보고
`be-hotfix-funnel-1-report.md`(같은 폴더) — 바꾼 파일 · diff 요약 · 테스트 수치 · 실물 1회 결과. 완료 보고 두 명령(subject 「backend 완료: 유입 category 핫픽스」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448`).
