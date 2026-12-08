import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = "ae8cec61b459692fc074100386cb33a45b0665d9"
SRC = (f"[계약 원천] mediness PR #967 이 main 에 스쿼시 머지됨({MAIN[:8]} · 2026-11-26) — baseline = 그 main(spec-baseline:ready) · DAY-SPEC-001 개정 ⑭ · 002 개정 ㉛(규칙 17 · 25 · 28 · 29 · 34 · 41 · 42 · U-15 · U-17 · §4 X1 ~ X26) · 003 개정 ㉑(U-23 · D-7 · OQ-A65) · 007 고침 5 가 main 에 있음 → v1 의 「main 판 개정 전 · 재결속 예정」 해소. "
       "v2 = 같은 idempotency key · contract_version 2 · 범위 추가(planner-wp-2 Issue 댓글 ①~⑤ · 사용자 2026-11-26) · E2E 3차 점유 규칙(room-rule-2-decision.md 1 ~ 9 · 스펙 sync-7 · sync-8)을 target_delta · acceptance 에 반영.")
SCOPE = f"2026-11-26 재결속 — #967 머지(main {MAIN[:8]}) · 구현 = CENTURION_DAY#292(dev 스쿼시 d03baacb · Closes #289 · #290 · #291) · v1 승인 뒤 늘어난 범위를 계약에 넣음(아래 target_delta [v2] 줄 · acceptance [v2] 항목)."
add = {
"wp1-be": {
 "td": [
  "[v2 ① 담당자 없는 「방 배정」] 자동 완료 때 같은 회차 KOS 원본(`assignee_external_ids`)이 빈 「방 배정」이면 `change-tasks-assignees`(시스템 계정 KOS id) → `change-tasks-complete` 순서 · KOS 담당자가 DAY 에 없는 직원이면 완료 하나만 · [귀가 대기]는 DAY 사본 기준(한계) — 규칙 41 ④ · 17 · OQ-110 ⓐ.",
  "[v2 ② 방 넣기] 시술 대기 이후 방문의 방 없고 끝나지 · 취소되지 않은 시술 작업에 **회차마다** `change-tasks-room` 카드 방(`visit.room_id` · 폴백 없음 — 카드 방이 없으면 방 넣기 · 자동 완료 둘 다 없음 · 검수 r7 S1) · 자동 완료와 같은 거름(반영 대기 · 오늘 실패 · 방문 잠금 · 시스템 토큰) · 같은 회차면 assignees → room → complete 한 조작 · 단독이면 event_log `task.auto_room` — 규칙 41 ④ · KOS 쓰기 표 · X20.",
  "[v2 ③ KOS 담당자] 호출 · 재호출 · 바로 시작(새 assignees 쓰기 — doctors → assignees → flow-step) · [귀가 대기]의 KOS 담당자 = 누른 직원 KOS id(없으면 시스템 계정) · 자동 완료만 시스템 계정 · 집도의 무변화 · 간호관리차트 담당자는 DAY 값 · 고객 이력 「간호 관리」 열 = 차트 작성자만 — 규칙 25 · 34 · 17 · X21.",
  "[v2 점유 = 열린 「방 배정」 · v1 A5 「완료된 「방 배정」도 점유」 대체] 점유 = `status` ∉ {done · canceled} 인 「방 배정」의 방 ≠ 카드 방(완료는 점유 아님 · KOS 와 같음) — 점유 띠 · [복귀하기] · 「배정됨」 · 방별 순 ④ · 예약 상세 「사용 중」(`room_takers`) · 「방 배정 있음」은 취소 아님 그대로 · KOS 쪽 시술만 이동을 DAY 가 추측하지 않음 — 규칙 28 · 29 · 42 · U-15 · SPEC-007 고침 5 ② · X22 · X23.",
  "[v2 자동 완료 대상 좁힘] 규칙 41 ① 대상 = 열린 「방 배정」 중 방 = 카드 방인 것만 · 다른 방 = 점유로 열어 둠(점유 이동이 남긴 · 만든 것 포함) · 방 없는 「방 배정」은 방이 카드 방과 같아지는 회차까지 건너뜀(X24) · 「방 배정」 방 ≠ 시술 방 · 열린 채 KOS 시술만 이동한 방문은 점유로 [귀가 대기]까지 미완료(결정 9 · X25 · X26).",
  "[v2 점유 이동] 지금 방의 열린 「방 배정」만 남김 · 없으면(완료뿐) `add-flow-tasks` 로 새로 만들어 원래 방에 남김(X3 연쇄) · 완료된 「방 배정」은 나머지와 같이 새 방 · complete=false 다시 열기 안 씀 — 규칙 28 · 결정 8.",
  "[v2 ⑤ 검수 결정] 시스템 계정 직원 없으면 자동 완료 안 쌓음(warning 1줄 · r1 L3) · `room.title` · `toRoom.title` null 안 냄(지운 방도 저장된 이름 · r1 L10/L16) · 지운 방에 잡은 점유도 그 방 칸 맨 뒤(L6) · since null ② = 같은 단계 맨 뒤(L7) — fix-1-decisions.md.",
 ],
 "acc": [
  "A10: [v2] 담당자 없는 「방 배정」 — 같은 회차 KOS 원본 담당자 빈 것만 assignees → complete · KOS 담당자 = DAY 에 없는 직원이면 완료 op 하나 · 시스템 계정 직원 없으면 안 쌓음 — pytest.",
  "A11: [v2] 방 넣기 — 회차마다 · 카드 방 · 카드 방 없으면 방 넣기 · 완료 둘 다 없음 · 반영 대기 · 오늘 실패 건너뜀 · 같은 회차 assignees → room → complete 순서 · 단독 `task.auto_room` · 시스템 토큰 — pytest.",
  "A12: [v2] KOS 담당자 = 누른 직원(호출 · 재호출 · 바로 시작 · [귀가 대기]) · 없으면 시스템 계정 · 자동 완료 = 시스템 계정 · 고객 이력 「간호 관리」 = 차트 작성자만 — pytest.",
  "A13: [v2 · A5 대체] 점유 = 열린 「방 배정」만(완료 = 점유 아님) · 자동 완료 = 카드 방과 같은 방만 · 방 없는 「방 배정」 건너뜀 → 방 들어온 회차에 완료 · 점유 이동 = 열린 것만 남김(없으면 새로 만듦) · 룸 ≠ 시술실 · 열린 채 시술만 이동 = 점유 · [귀가 대기]까지 미완료 · 예약 상세 「사용 중」 = 열린 점유 — pytest(박선호 · 시연고객06 · 오소율 사례 포함).",
 ],
 "replace_acc": {"A5": "A5: 점유 · 배정됨 — ~~완료된 「방 배정」도 점유(hold) 유지~~(→ v2 A13: 점유 = 열린 「방 배정」만) · 귀가 대기 방문 점유는 「배정됨」 · `holdRoom` 에 안 셈 · 상담 대기 · 상담 진행(방 있음) 방문의 방 = 「배정됨」 · 방 옮기기 · 복귀 판정 무변화(X1 · X2 · X4 · X5 · X17) — pytest."},
},
"wp2-web": {
 "td": [
  "[v2 ④ 칸 높이] 방별 순 한 줄 = 그 줄에서 가장 큰 칸 높이 · ③ = 고정 높이 + 안쪽 스크롤(시술대기 순과 같은 안쪽 구조) · ① ② ④ = 최소 판 카드 한 장 높이 · 메모 펼치기 = 그 줄이 메모가 늘어난 만큼만 늘어남(transitionend · 창 · 글자 크기 바뀜 때 다시 잼) — U-17 · r4 L4 · r5 L5.",
  "[v2 ⑤ 검수 결정] 방 칸 격자 gap 12(앱과 같음 · L12) · ④ 여러 줄 간격 4px(웹 · 앱 같게 · L14) · `room.title` · `toRoom.title` 없으면 그 ④ 줄 안 그림 · 칸 머리 이름 null = 빈 글자(L10/L16) · `test_screen_copy.py` 두 줄 사후 승인(W6) — fix-1-decisions.md.",
  "[v2 점유 규칙] ④(hold) = 열린 「방 배정」 점유만(서버 `roomView` 그대로 · 웹은 다시 계산 안 함 — WP-1 v2).",
 ],
 "acc": [
  "A5: [v2] 칸 높이 — 줄 = 가장 큰 칸 · ③ 고정 높이 안쪽 스크롤 · ① ② ④ 최소 카드 한 장 · 메모 펼침이 그 줄만 메모만큼 늘림 · 다시 재기(transitionend · resize) — pytest · node 시험.",
  "A6: [v2] gap 12 · ④ 줄 간격 4px · 이름 null 이면 ④ 줄 없음 · 칸 머리 빈 글자 — pytest · 파일 검사.",
 ],
},
"wp3-app": {
 "td": [
  "[v2 ④ 칸 높이] 앱 ③ = 앱 판 카드 그대로(내용 높이) · 메모 펼치기 없음(웹만) — U-23 · r4 W2 · r5 L4.",
  "[v2 ⑤ 검수 결정] D-7 = 배포 순서(서버 먼저)로 지킴 · 옛 서버면 방별 순 빈 화면(깨지지 않음 · W7) · 한 칸 안 ①②③④ 는 앱 판 카드 머리를 따름(OQ-A65 · W8) · ④ 줄 간격 4px · 이름 null 이면 ④ 줄 안 그림(L10/L16 · L14) — fix-1-decisions.md.",
  "[v2 점유 규칙] ④(hold) = 열린 「방 배정」 점유만(서버 `roomView` 그대로 · 앱은 다시 계산 안 함 — WP-1 v2).",
 ],
 "acc": [
  "A5: [v2] ③ 내용 높이 · 옛 서버(roomView 없음) 방별 순 빈 화면 · 이름 null 이면 ④ 줄 없음 · ④ 줄 간격 4px — flutter test.",
 ],
},
}
for w, x in add.items():
    a = json.load(open(f"{D}/{w}-request-v1.json"))
    a["contract_version"] = 2
    a["spec_baseline_revision"] = MAIN
    a["scope_delta"] = SCOPE
    a["target_delta"] = [SRC] + a["target_delta"][1:] + x["td"]
    a["review_surface"] = [SRC] + a["review_surface"][1:]
    acc = a["acceptance"]
    for k, v in x.get("replace_acc", {}).items():
        acc = [v if s.startswith(k + ":") else s for s in acc]
    a["acceptance"] = acc + x["acc"]
    json.dump(a, open(f"{D}/{w}-request-v2.json", "w"), ensure_ascii=False, indent=1)
print("ok")
