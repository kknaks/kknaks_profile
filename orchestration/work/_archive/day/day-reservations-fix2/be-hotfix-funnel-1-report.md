# be-hotfix-funnel-1 결과 보고 — KOS 예약 유입 `category` 빈 값 → `"FUNNEL"`

## 상태: done

- 워크트리 `kknaksss/day-reservations-fix2`(base `origin/dev` `7ed17b67`). 커밋 · push 없음(변경만 남김)
- 실물 확인 스크립트: `/private/tmp/day-hotfix-funnel/`(`live.py` · `log.md`)

## 수행 — 바꾼 파일

| 파일 | 바뀐 것 |
|---|---|
| `backend/day/emr/kos/writes.py` | ① 상수 `FUNNEL_CODE_CATEGORY = "FUNNEL"` 추가. `CANCELED` 옆에 두고 근거 주석을 달았다 ② `_funnel_body` 의 `"category": f.category` → `"category": FUNNEL_CODE_CATEGORY` |
| `backend/day/emr/kos/mapper.py` | `funnel()` 독스트링과 주석만 사실대로 고침. `get-codes FUNNEL` 행의 `category` 는 코드 종류(늘 `"FUNNEL"`)이고, 유입 분류 id 칸은 없다. 동작 변경 없음(`category_external_id=None` 그대로) |
| `backend/tests/day/emr/test_reservation_writes_plan.py` | W3 본문 단언의 `"category": "cat-1"` → `"FUNNEL"`(깨진 기존 단언). 새 단위 테스트 `test_유입_category_는_늘_KOS_코드_종류_FUNNEL[""/"cat-1"]`: `_funnel_body` 의 category 는 `"FUNNEL"` 이고 `""` · `CODE_CATEGORY_UNSPECIFIED` 가 아니다 |
| `backend/tests/day/emr/test_reservation_request_writes_plan.py` | W4(`with_memo_funnel`) 테스트에 `body.funnel.funnel.category == "FUNNEL"` 단언 1줄 |

- W3 · W4 가 같은 함수를 쓰는지 확인했다. `_funnel_body` 를 부르는 곳은 둘뿐이다: `writes.py:364`(W3 `reserve`) · `:393`(W4 `update-reservation` `with_memo_funnel`). 한 곳을 고쳐 둘 다 고쳐졌다.
  - ext 파트너 예약(`ext_reads.send_partner_booking`)은 유입 본문을 짓지 않는다(`grep '"category"' backend/day` 의 유입 쓰기는 `writes.py` 한 곳).
- **`FunnelRefData.category` 칸과 FUNNEL_CATEGORY 외부 id 조회(`services/reservation_write_base.py:228-234`)는 그대로 두었다.**
  - 본문에서만 뺐다. 그 칸을 읽는 곳은 `_funnel_body` 뿐이라 이제 쓰이지 않는다.
  - mapper 가 `category_external_id=None` 으로 늘 비워서 지금 값도 늘 `""` 이다.
  - 지우면 DTO · 서비스 · 테스트 3파일(`FunnelRefData(…, "cat-1", …)` 생성 2곳 포함)이 같이 바뀌므로, 핫픽스 최소 변경 원칙에 따라 남겼다. 정리는 묶음 작업에서 할 후보다.

## 검증

- `cd backend && uv run pytest -q tests/day/emr/test_reservation_writes_plan.py tests/day/emr/test_reservation_request_writes_plan.py tests/day/emr/test_kos_mapper.py` → **38 passed**
  - 고친 뒤 두 계획 파일만 = 23 passed. mapper 주석만 바뀐 `test_kos_mapper.py` 를 더해 38
- `uv run ruff check`(만진 4파일) → All checks passed · `ruff format --check` 4파일 통과 · `mypy`(writes · 테스트 2) no issues
- 전체 `scripts/check.sh` 는 돌리지 않았다(브리프 「건드린 부분만」). 테스트에서 private `_funnel_body` 를 import 하는데, 같은 폴더 다른 테스트에도 private import 가 있어 같은 꼴이다.

## 실물 1회 (데모 지점 · 데모 확인 통과 뒤)

- 기존 시험 고객 「남궁하나(시험)」(`6b0d233a`)로 **2026-12-04 11:00** 앞날 예약 1건을 보냈다.
- 본문 = DAY `KosWritePlanner().plan(ReserveWriteData(…, funnel=FunnelRefData(유입 하나, category="")))` 결과 그대로다. 유입 분류 id 는 서비스와 같게 빈 값으로 넣었다.

| 단계 | 결과 | O / X |
|---|---|---|
| 계획 본문 `funnel.funnel.category` | `"FUNNEL"` | O |
| 내부 `reserve` | 200 · 0.06초 · `1553f6bb` | O |
| `get-schedule-detail` `reservation.funnel.funnel.category` | `"FUNNEL"` · 유입 id 같음 | O |
| `get-schedule-list-items`(startDateTimeUtc 12-04 KST 하루) | 2행 · `CODE_CATEGORY_UNSPECIFIED` **0행** · 이 예약 목록에 있음 | O |
| 공개 `cancel-reservation`(DAY W5 계획 본문) | 200 · `reservation.status = CANCELED` | O(닫음) |

## 계약 대조

- KOS 쓰기 경로 · 본문 키는 그대로이고, `category` 값만 바뀐다(`""` → `"FUNNEL"`).
- outbox `expect` 는 유입 id 만 보므로 바뀌지 않는다.
- migration · API 계약 변경 없음.

## 이슈 · 코디가 확인할 것

- 이미 KOS 에 `CODE_CATEGORY_UNSPECIFIED` 로 저장된 예약(be-kos-ui-crash-1 문제 행)은 이 핫픽스로 고쳐지지 않는다. 데이터 정리는 별도다.
- prod 실제 지점 KOS 에 같은 빈 값이 이미 들어갔는지는 확인하지 않았다(범위 밖).
- `FunnelRefData.category` · FUNNEL_CATEGORY 조회는 이제 쓰이지 않는 코드다. 지울지는 다음 묶음에서 정할 후보다.
