"""v2 request → v3(SPEC PR mediness#981 main 머지 뒤 재결속). 인자 = 머지된 origin/main full SHA."""
import json, sys
BASE = sys.argv[1]
assert len(BASE) == 40
COMMON = ("2026-12-08 v3 — SPEC PR mediness#981 main 머지(c5c2e478) 뒤 재결속 · baseline = 머지된 main · 「[계약 원천 v2] 미머지 PR」 줄 뗌 · DAY-SPEC-000 우리 개정 ⑬ → ⑭(main #984 ⑬ 과 번호 겹침 · 내용 같음). "
          "v2 뒤 바뀐 계약(SPEC 에 반영됨 — 007 고침 19 보충 4 · spec-sync 2): 고침 5 [상담 대기] + 「오늘」 ✓ 시술권 작업(#342) · 고침 6 [예약 변경] 유입 경로 · 예약 메모(#340) · 고침 7 F1 ~ F10(F8 · F9 = #340 · 나머지 #342). "
          "구현 = CENTURION_DAY#345(dev 머지 3be71269 · 본체 · 고침 1 ~ 5) · #346(dev 머지 c7fbba19 · 고침 6 · 7 · CI 고정본).")
EXTRA = {
 "a-book": "[v3] 고침 6(사용자 12-08 · DAY-SPEC-007 spec-sync 2): [예약 변경] 창 유입 경로 · 예약 메모 고침 — form `funnel_id` · `memo`(키 없음 = 그대로 · 유입 「선택」 = 안 바꿈 · 메모 빈 = 비움 · 목록 밖 400) · W4 `funnel` · `reservationMemo` 바뀐 칸만(실물 5건 O · ~~OQ-D02 보기만~~) · F8 [예약 변경] 시간 처음 값 = 지금 예약 시각(열 비면 첫 자원 열 · 목록 밖이면 그 시각 한 줄) · F9 담당자 = [변경 저장] · 옮기기를 누른 직원(W4 최상위 `reservationAssignee{id, name}` · 같으면 키 없음 · 실물 O · ~~D8 바꾸기 없음~~) · 귀가희망시각 비움 = 빈 글 `\"\"`(실물) · F6 등록 창 새 고객 생년월일 = DS 달력 + 연도 → 월 → 일.",
 "b-board": "[v3] 변화 없음(#345 그대로 · v2 뒤 계약 바뀜 없음).",
 "c-detail": "[v3] 고침 5(사용자 버그 12-08 · DAY-SPEC-007 고침 19 보충 4): [상담 대기] + 「오늘」 ✓(시술만 끔) = form `line_ids` · W13 ① 꼴 시술권 작업을 같이 넣음 · 순서 A(방 배정 → 시술권 작업 → 방 지정 → CONSULTATION_WAITING → 상담 · 실물) · 체크 없음 = 그대로 · 귀가 = 작업 전부 취소(OQ-D88) / 고침 7(spec-sync 2): F1 상세 지정원장 = 보기만(`PUT …/doctor` · W16 없앰) · F2 진행 줄 없앰 → 초진 문진 줄 · 신분확인 줄(`detail.questionnaire_request` · `scan_request` · 앱 `questionnaireRequest` · `scanRequest` · 시간 지남 = 처음 상태) · F3 DS 콤보 · F4 연락처 처음 값 묶음 · F5 계정 없으면 종류 「선택」 · F6 생년월일 DS 달력 · F10 [상담사 ▴] = 방 고르기 꼴 / 코드 검수: 반영 대기 = [고객 정보 수정] 꺼짐(`customer_pending`) · 수정 중 SSE 안 받음 · 바뀐 칸만 · SNS = 연락처 권한일 때만.",
}
def renum(x):
    if isinstance(x, str): return x.replace("000 개정 ⑬", "000 개정 ⑭").replace("000 ⑬", "000 ⑭")
    if isinstance(x, list): return [renum(y) for y in x]
    if isinstance(x, dict): return {k: renum(v) for k, v in x.items()}
    return x
for n, extra in EXTRA.items():
    d = json.load(open(f"{n}-request-v2.json"))
    assert d["target_delta"][0].startswith("[계약 원천") and d["review_surface"][0].startswith("[계약 원천")
    d["target_delta"].pop(0); d["review_surface"].pop(0)
    d = renum(d)
    d["non_goals"] = [x.replace("SPEC PR #981 머지 — 이 Delivery 밖(사람 gate)", "— 이 Delivery 밖(사람 gate · SPEC PR #981 은 main 머지 c5c2e478)") for x in d["non_goals"]]
    d["target_delta"].append(extra)
    d["contract_version"] = 3; d["spec_baseline_revision"] = BASE
    d["scope_delta"] = COMMON + " 이 묶음: " + extra
    json.dump(d, open(f"{n}-request-v3.json", "w"), ensure_ascii=False, indent=1)
print("ok")
