"""Delivery B request v2 — review-doc-2 F1 반영(1시간 회차 범위 = 오늘 방문 + 오늘 일정 고객 · 사용자 (가)) · v1 에서 파생."""
import json
D = "/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/delivery/"
r = json.load(open(D + "reservation-modal-memo-request-v1.json"))
r["contract_version"] = 2
r["scope_delta"] = ("review-doc-2 F1 · 사용자 2026-12-10 (가)(코디 planner-b-3 지시): 특이사항 1시간 회차가 읽는 고객 범위를 「오늘 방문한 고객(지금 get-visitors 최근 방문 순)」 + 「오늘 일정(예약 포함 · 오늘 0 ~ 24시 KST) 고객의 고객 상세」로 넓힘 · "
  "그 밖(내일 이후 예약 · 지난 날)은 그날 회차나 수동 백필 · 완료 조건 B4 에 오늘 예약만 있고 접수 전인 고객 1건 확인 추가 · SPEC = mediness #990 0603dd08(DAY-SPEC-007 고침 24 고침 2 · DAY-SPEC-000 ㉓ 고침 1).")
def sub(lst, old, new):
    hit = [i for i, s in enumerate(lst) if old in s]
    assert len(hit) >= 1, old
    for i in hit: lst[i] = lst[i].replace(old, new)
for k in ("target_delta", "review_surface"):
    sub(r[k], "kknaksss/day-room-memo-fix1-spec 04499267", "kknaksss/day-room-memo-fix1-spec 0603dd08")
    sub(r[k], "DAY-SPEC-007 고침 24 · 고침 24 고침 1 · DAY-SPEC-000 개정 ㉒ · ㉓", "DAY-SPEC-007 고침 24 · 고침 1 · 고침 2 · DAY-SPEC-000 개정 ㉒ · ㉓ · ㉓ 고침 1")
A = [i for i, s in enumerate(r["target_delta"]) if s.startswith("[특이사항 원천 — A]")][0]
r["target_delta"][A] = ("[특이사항 원천 — A] DAY-SPEC-000 개정 ㉓ · ㉓ 고침 1 · DAY-SPEC-007 OQ-D106 닫음 · 고침 2: `customer.customer_notes` = KOS 고객 상세 `memo` — 1시간 KOS 키 보충 회차 `emr/kos/mapper_kos_keys.py` `customer_row`(:441~476 · 지금 `migratedMemo → legacy_notes` 만)에 `memo → customer_notes` · "
  "**회차가 읽는 고객 = ⓐ 지금처럼 `get-visitors` 최근 방문 순(오늘 방문한 고객 · `services/emr_kos_keys.py:194~256` `apply_customer_pages` · 지금 장 수 상한 그대로) + ⓑ 오늘 일정(예약 포함 · 오늘 0 ~ 24시 KST)에 있는 고객의 고객 상세(`get-visitor` 단건 또는 같은 값을 주는 조회)** · 호출 수 ≈ 오늘 일정 고객 수 / 시간(데모 ≈ 16) · 상한 · 페이지는 지금 회차 관례 — 새 고정 한도 없음(필요하면 구현 때 확인 · Issue 에 기록) · "
  "이 고객들 반영 지연 최대 1시간 · 그 밖(내일 이후 예약 · 지난 날)은 그날 회차나 수동 백필 `--stage kos_keys` · 화면 열 때 KOS 다시 읽기 없음(C 안 함) · 같은 매퍼를 쓰는 고객 단건 읽기(`emr/kos/ext_reads.py:60`)가 DB 에 쓰는지 = 구현 때 확인.")
s = [i for i, x in enumerate(r["review_surface"]) if x.startswith("동작 변화")][0]
old = "특이사항이 KOS 고객 상세 값으로 1시간 안에 들어옴(지금 비어 있던 고객들 — dev 데모 지점 채워진 고객 4/731)"
assert old in r["review_surface"][s]
r["review_surface"][s] = r["review_surface"][s].replace(old, "특이사항이 KOS 고객 상세 값으로 들어옴 — **오늘 방문 · 오늘 일정(예약 포함) 고객은 1시간 안 · 내일 이후 예약 · 지난 날 고객은 그 고객이 오늘 일정에 드는 날의 회차나 수동 백필까지 안 들어옴**(지금 비어 있던 고객들 — dev 데모 지점 채워진 고객 4/731)")
b = [i for i, x in enumerate(r["acceptance"]) if x.startswith("B4(")][0]
old = "③ dev 실물 1회 — KOS 에 고객 메모가 있는 고객(dev 고객 차트 744)의 예약 상세 「특이사항」 줄에 1시간 KOS 키 보충 회차(또는 수동 백필 `--stage kos_keys`) 뒤 그 글이 보임."
assert old in r["acceptance"][b]
r["acceptance"][b] = r["acceptance"][b].replace(old, old[:-1] + " ④ **오늘 예약만 있고 접수 전인 고객 1건** — KOS 고객 상세에 메모를 넣은 뒤 1시간 KOS 키 보충 회차 뒤 예약 상세 「특이사항」 줄에 보임(오늘 일정 고객 범위 ⓑ) ⑤ 1시간 회차의 고객 상세 호출 수 · 시간을 로그로 1회 기록.")
r["acceptance"][b] = r["acceptance"][b].replace("매퍼 시험 — 1시간 회차가 `memo → customer_notes`", "매퍼 · 회차 시험 — 1시간 회차가 `memo → customer_notes` · 오늘 일정 고객(오늘 방문 기록 없음)도 읽음")
json.dump(r, open(D + "reservation-modal-memo-request-v2.json", "w"), ensure_ascii=False, indent=1)
print("ok")
