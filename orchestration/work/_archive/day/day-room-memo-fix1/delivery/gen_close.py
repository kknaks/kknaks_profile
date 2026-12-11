"""마감 재결속 — SPEC PR mediness#990 main 스쿼시 머지(38f71460) 뒤 같은 key · version+1. 인자 = 머지된 origin/main full SHA."""
import json, sys
BASE = sys.argv[1]; assert len(BASE) == 40 and BASE.startswith("38f71460")
OUT = "/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/delivery/"
IMPL = ("구현 = CENTURION_DAY#364(A #361 + B #362 한 PR · dev 스쿼시 b5e78b7c · head ea03f59f · origin/dev #363 위로 rebase) · "
        "dev 배포 12-10 · dev QA FAIL 0(qa-1) · 로컬 ./scripts/check.sh 전체 4355 passed · prod 배포 12-11(stg · prod = 095fb54a · prod migrate 0047 → 0049).")
def common(old, new):
    return (f"2026-12-11 v{new} — SPEC PR mediness#990 main 스쿼시 머지(38f71460) 뒤 재결속 · baseline = 머지된 main · "
            f"「[계약 원천] 미머지 PR」 줄 뗌 · v{old} 뒤 계약 바뀜은 아래 「구현 중 바뀐 것」만. " + IMPL)
DEP_OLD = "SPEC PR mediness#990 머지 뒤 baseline 재결속(사람)"
DEP_NEW = "SPEC PR mediness#990 main 머지 38f71460 — 이 v 가 그 재결속"
NG = {
 "dev 배포 · SPEC PR #990 머지 — 이 Delivery 밖(사람 gate).":
   "dev · prod 배포 — 이 Delivery 밖(사람 gate · dev 12-10 · prod 12-11 배포 됨 · SPEC PR #990 은 main 머지 38f71460).",
 "prod 백필 · dev → prod 배포 · SPEC PR #990 머지 — 이 Delivery 밖(사람 gate · dev 백필 `--stage kos_keys` 는 코디).":
   "prod 백필 · dev → prod 배포 — 이 Delivery 밖(사람 gate · dev 백필 `--stage kos_keys` 는 코디 12-10 · prod 배포 12-11 · prod 백필 안 함 = 1시간 회차가 채움(사용자 12-11) · SPEC PR #990 은 main 머지 38f71460).",
}
I = {
 "room-assign-revert": ("room-assign-revert-request-v1.json", 1,
  "[v2 구현 중 바뀐 것] 계약 바뀜 없음(규칙 · 걷어낼 것 · 남길 것 그대로). 구현 중 정한 것 · 보강만 — "
  "① 배포 순간 쓰기 큐의 `room_assign.auto_hold` 행 = 코드 처리 없이 배포 전 dev 큐 확인(코디 12-10 · qa-1 A6: 살아 있는 hold 행 0 · pending 9 은 모두 지운 행 · 배포 뒤 failed · unknown 0) "
  "② R4 실물 e2e = 로컬 대신 dev 배포 뒤 dev 데모 지점에서 1회(코디 · 사용자 이의 없음 · qa-1 A1 ~ A6 PASS) "
  "③ 시험 보강 — [점유 이동] 연쇄를 회차가 쌓으면 발송을 바로 깨움(`test_board_room_assign_auto.py` · 코드 검수 1 WARN-1) "
  "④ 정형 검증 source-map 다시 기록(`write_stage.drop_changes` 삭제 = 의미 영향 없음) "
  "⑤ origin/dev #363 위로 rebase — `follow_room_assign` 의 #363 `sequences` · `ticketIds` 그대로 두고 hold 블록만 뺌."),
 "reservation-modal-memo": ("reservation-modal-memo-request-v2.json", 2,
  "[v3 구현 중 바뀐 것] "
  "① OQ-D104 정함(코디 12-10 · fe-2) — 예약 모달 안 메모 칸(`[data-cc-memo-detail][open]`)이 열려 있으면 모달 다시 받기를 미루고, 칸이 닫히면(저장 · 취소 · Esc · 저장 응답 OOB) 한 번 받음 · [고객 정보 수정] · 모달 팝오버와 같은 규칙 · 새 문구 없음 · 고객 차트 그대로(DAY-SPEC-007 OQ-D104 글은 spec-sync 몫) "
  "② 메모 권한 = origin/dev #363(rebase)이 넣은 `customer.memos` 접근값(`memo_access`) 그대로 — 쓰기 = 추가 · 수정 · 삭제 / 읽기 = 목록만(쓰기 단추 없음) / 숨김 = 예약 모달에 블록 안 그림. 「권한 = 지금 API 그대로」의 「지금」이 #363 판으로 바뀐 것 · 새 규칙 없음(DAY-SPEC-000 ㉒ 권한 글은 spec-sync 몫) "
  "③ B4 ① `get-visitors` 목록 `memo` 칸 실측 = 있음(fix-2 · 데모 지점 · 목록 길이 = 단건 길이) "
  "④ 실물 확인 = 로컬 대신 dev 배포 뒤 dev 에서(qa-1 B1 ~ B8 PASS · B6 권한 · B2 403 · B4 ⑤ 회차 호출 수 · 시간 로그는 실물 확인 못 함 — 화면 시험 · 회차 시험으로 대신) "
  "⑤ 1시간 회차 결과 키 `customers` 에 `details`(read · failed) 더함 · 오늘 일정 고객 단건 읽기에 새 고정 한도 없음(계약대로)."),
}
for n, (src, old, extra) in I.items():
    d = json.load(open(OUT + src)); new = old + 1
    assert d["contract_version"] == old, (n, d["contract_version"])
    assert d["target_delta"][0].startswith("[계약 원천") and d["review_surface"][0].startswith("[계약 원천")
    d["target_delta"].pop(0); d["review_surface"].pop(0)
    d.pop("scope_delta", None)
    d["non_goals"] = [NG.get(x, x) for x in d["non_goals"]]
    d["execution"]["dependencies"] = [DEP_NEW if x == DEP_OLD else x for x in d["execution"]["dependencies"]]
    if n == "reservation-modal-memo":
        d["non_goals"] = [x if not x.startswith("OQ-D104") else "OQ-D104 — 구현 중 코디가 정함(v3 ① · 메모 칸 열린 동안 다시 받기 미룸 · 닫히면 한 번)." for x in d["non_goals"]]
        d["review_surface"] = [x if not x.startswith("열린 채 = DAY-SPEC-007 OQ-D104") else "구현 중 닫힌 것 = OQ-D104(v3 ①) · `get-visitors` 목록 `memo` 칸 있음(fix-2 · B4 ①) · `ext_reads` 단건 = 같은 원천(be-3). 실물 확인 못 함 = B6 메모 권한(계정 하나) · B2 403 · B4 ⑤ 회차 호출 수 · 시간 로그(qa-1)." for x in d["review_surface"]]
        d["execution"]["open_questions"] = [
            "DAY-SPEC-007 OQ-D104 — 구현 중 정함(v3 ①) · SPEC 글 닫기는 spec-sync 몫",
            "`ext_reads` 단건 경로 — `get-visitor.memo` → `customer_notes` 를 같은 원천으로 씀(be-3 · 원천 규칙과 맞음)",
            "1시간 회차 고객 상세 호출 수 · 시간 실측(B4 ⑤ · 코드 검수 2 WARN-2) — dev 서버 로그 확인 못 함 · 큰 지점 상한 · 동시성 필요 여부는 운영 관찰 뒤"]
    if n == "room-assign-revert":
        d["execution"]["open_questions"] = [
            "배포 순간 쓰기 큐 `auto_hold` 행 — 코드 처리 없이 배포 전 dev 큐 확인으로 닫음(v2 ① · qa-1 A6 살아 있는 행 0)",
            "회차 요약 로그 키(`held=` · `failed_hold=` · `hold_unsupported=`)를 읽는 운영 쿼리 유무(research §1-4 4) — 미확인(남김)"]
    d["target_delta"].append(extra)
    d["contract_version"] = new; d["spec_baseline_revision"] = BASE
    d["scope_delta"] = common(old, new) + " 이 묶음: " + extra
    s = json.dumps({k: v for k, v in d.items() if k != "scope_delta"}, ensure_ascii=False)
    assert "미머지" not in s and "[계약 원천" not in s, (n, [x for x in ("미머지", "[계약 원천") if x in s])
    json.dump(d, open(OUT + f"{n}-request-v{new}.json", "w"), ensure_ascii=False, indent=1)
    print(n, "v", new, "#990 mentions:", s.count("#990"))
