"""마감 review-delivery 요청(merged). 근거 = CENTURION_DAY b5e78b7c 시험 file:line · dev QA(qa-1) 실물 · 코드 검수 1 · 2."""
import json
OUT = "/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/"
HEAD, MERGE = "ea03f59fecea87fd3ebc2180727ddb770756396f", "b5e78b7c3c6e4d6ea947bd5f66792d721d87a5cd"
BASE = "38f71460937417b68c30ce750baf6b5c4d4b24a4"
B = "backend/tests/day/board/"; W = "backend/tests/day/web/"; E = "backend/tests/day/emr/"; JS = "scripts/frontend/tests/"
Q = "qa-1-report.md"
ALL = "로컬 ./scripts/check.sh 전체 4355 passed(PR 전 한 번 · 사용자 결정)"
I = {
361: ("room-assign-revert", 2, {
 "R1": [B+"test_board_room_assign_no_create.py:41", B+"test_board_room_assign_no_create.py:55", B+"test_board_room_assign_auto.py:177", B+"test_board_room_assign_auto.py:570", B+"test_board_room_assign_auto.py:486", B+"test_board_room_rule_2.py:65", B+"test_board_room_rule_2.py:117", B+"test_board_room_rule_2.py:231", B+"test_board_rules_rooms.py:152", "review-1-report.md 볼 것 1 — 뮤턴트(base 7d00fdd5 에 새 시험) 5 failed / 5"],
 "R2": [B+"test_board_room_assign_no_create.py:67", "review-1-report.md 볼 것 1 — board_tasks.py = 03262824 와 바이트 동일 · finish = change-tasks-complete 하나"],
 "R3": ["review-1-report.md 검증 표 — R3 grep(backend taut.toml scripts docs .agents) 0건 · 점유 파일 diff 0 · ROOM_TAKEN_STEPS 줄 변경 0 · migration 0", B+"test_board_rules_rooms.py:152", ALL],
 "R4": [Q+" A1 ~ A6 PASS — dev b5e78b7c · 데모 지점 · ① 시술 대기 진입 → change-tasks-complete confirmed +1.47s · add-flow-tasks 0 ② DAY [종료] = complete 1행 · KOS 마지막 시술 완료 → 「방 배정」 안 생김 ③ [점유 이동] → 원래 방 「방 배정」 · 시술 새 방 · 1.38s ④ [귀가 대기] → 남은 「방 배정」 완료 · PROCEDURE_DONE · 원내 현황 「귀가 대기 · 접수」 · 캡처 qa-shots/A*.png (로컬 대신 dev 실물 — v2 ②)", B+"test_board_room_assign_auto.py:399", B+"test_board_room_assign_auto.py:431"],
}),
362: ("reservation-modal-memo", 3, {
 "B1": [W+"test_reservation_detail_memo_screen.py:105", W+"test_reservation_detail_memo_screen.py:187", W+"test_reservation_detail_memo_screen.py:181", Q+" B1 PASS — dev 실물 M1 ~ M8 · M7a 1440×1300 · 900 캡처 ↔ design/shots/*-after.png · 2열 순서 · 동행 전체 폭 · 예약메모 152px · 새 문구 0 · 차이 1 = M3 ⋮ 숨김(OQ-D105 결정대로 · 의도)"],
 "B2": [W+"test_reservation_detail_memo_screen.py:212", W+"test_reservation_detail_memo_screen.py:237", W+"test_reservation_detail_memo_screen.py:151", W+"test_reservation_detail_memo_screen.py:160", B+"test_reservation_detail_memo.py:27", B+"test_reservation_detail_staff_memo.py:86", B+"test_customer_chart.py:181", JS+"res-detail-memo.test.mjs:63", JS+"res-detail-memo.test.mjs:90", Q+" B2 · B4 · B5 PASS — 만들기 · 수정 · 별표 · 삭제 · [더 보기] · 빈 본문 · 101자 422 토스트 · 409 칸 안 [재조회] · 토스트 #day-toasts · 모든 단계 블록 · 겹쳐 열기 id 중복 0 · OQ-D104 미룸 → 닫으면 한 번. 403 · B6 권한은 실물 확인 못 함(계정 하나) — 화면 · 회차 시험으로 대신"],
 "B3": [B+"test_customer_chart.py:181", B+"test_customer_chart.py:236", W+"test_reservation_detail_memo_screen.py:223", Q+" B3 PASS — 고객 차트 추가 · ⋮ 수정 + 중요 · 삭제 · [더 보기] · ⋮ 숨김 · #cc-toasts · 「기존 고객 메모」 그대로", "review-2-report.md 차트 마크업 — id · 클래스 · 글자 그대로(data-cc-memos 속성 하나 더함)"],
 "B4": ["fix-2-report.md — ① get-visitors 목록 memo 칸 있음(데모 지점 · 목록 길이 = 단건 길이)", E+"test_customer_notes_source.py:42", E+"test_customer_notes_source.py:57", E+"test_customer_notes_source.py:110", E+"test_customer_notes_source.py:118", E+"test_customer_notes_source.py:177", E+"test_customer_notes_source.py:213", E+"test_customer_notes_source.py:235", Q+" B7 PASS(③ 차트 744 · KOS 고객 상세와 같은 글) · B8 PASS(④ 오늘 예약 · 접수 전 차트 745 · 1시간 회차 20:47 뒤 모달 특이사항 줄)", "⑤ 회차 고객 상세 호출 수 · 시간 로그 = 확인 못 함(dev 서버 로그 못 봄 · qa-1 B8 · 코드 검수 2 WARN-2) — 운영 관찰로 남김"],
 "B5": ["바꾼 파일 시험만 반복(be-3 · fe-1 · fe-2 · be-4 보고) · 전체는 PR 전 한 번", ALL],
}),
}
# #362: 구현이 SPEC 글과 달라진 두 곳 — spec-sync 몫(이 마감은 SPEC 본문 안 고침)
PER = {(362, "DAY-SPEC-007"): "update-required",   # OQ-D104 열린 채 → 구현이 정함(메모 칸 열린 동안 다시 받기 미룸)
       (362, "DAY-SPEC-000"): "update-required"}   # customer_memo 권한 글(작성자나 관리자) → #363 customer.memos 접근값
for issue, (n, v, acc) in I.items():
    ap = json.load(open(OUT + f"delivery/{n}-apply-v{v}-approved.json"))
    req = json.load(open(OUT + f"delivery/{n}-request-v{v}.json"))
    full = {a.split(":", 1)[0].strip().split("(")[0]: a.split(":", 1)[0].strip() for a in req["acceptance"]}
    assert sorted(full) == sorted(acc), (n, list(full), list(acc))
    body = {"delivery_issue": issue, "contract_digest": ap["contract_digest"], "contract_version": v,
            "spec_baseline_revision": BASE, "code_pr": 364, "code_pr_head_sha": HEAD, "code_merge_sha": MERGE,
            "acceptance": [{"id": full[k], "result": "pass", "evidence": e} for k, e in acc.items()],
            "per_spec": [{"spec": s, "result": PER.get((issue, s), "none")} for s in req["target_specs"]],
            "implementation": "conformant", "merged": True}
    json.dump(body, open(OUT + f"delivery/review-close-merged-{issue}.json", "w"), ensure_ascii=False, indent=1)
print("ok")
