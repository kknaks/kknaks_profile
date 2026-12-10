"""마감 재결속 — SPEC PR mediness#987 main 머지(e6f7191a) 뒤 같은 key · version+1. 인자 = 머지된 origin/main full SHA."""
import json, sys
BASE = sys.argv[1]; assert len(BASE) == 40
OUT = "/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/delivery/"
IMPL = "구현 = CENTURION_DAY#354(A · B · C · D 한 PR · dev 스쿼시 62ae72a5 · head e9f46908) · dev · prod 배포 12-09 저녁(prod migrate 0040 → 0047)."
def common(old, new):
    return (f"2026-12-10 v{new} — SPEC PR mediness#987 main 스쿼시 머지(e6f7191a) 뒤 재결속 · baseline = 머지된 main · 「[계약 원천] 미머지 PR」 줄 뗌 · v{old} 뒤 계약 바뀜은 아래 「구현 중 바뀐 것」만. " + IMPL)
NG_OLD = ("dev → prod 배포 · SPEC PR #987 머지 — 이 Delivery 밖(사람 gate).", "dev → prod 배포 · SPEC PR #987 머지 — 사람 gate.")
NG_NEW = "dev → prod 배포 — 이 Delivery 밖(사람 gate · 12-09 저녁 dev · prod 배포 됨 · SPEC PR #987 은 main 머지 e6f7191a)."
DEP_OLD = "SPEC PR mediness#987 머지 뒤 baseline 재결속(사람)"
DEP_NEW = "SPEC PR mediness#987 main 머지 e6f7191a — 이 v 가 그 재결속"
I = {
 "a-customer-info": ("a-customer-info-request-v1.json", 1,
  "[v2 구현 중 바뀐 것] A2 공용 콤보 「항목 한 줄」 = 떠 있는 목록만(제자리 목록 `.cc-filter-box` 등은 예전처럼 꺾임 허용) · 떠 있는 목록이 최대 폭(화면 폭 − 24)에 닿으면 가로 스크롤 대신 말줄임 + `title` 로 전체 글자(코드 검수 1 W2) · A3 ① 예약 카드 모달 · ③ 고객 차트 입력 칸 글자 들여쓰기를 콤보와 같게(브라우저 기본 2px 없앰 · QA 1 WARN · ① ③ 자리만)."),
 "b-hospital-board": ("b-hospital-board-request-v1.json", 1,
  "[v2 구현 중 바뀐 것] 없음(계약 그대로). 구현 보강만 — 부분 교체로 끼운 방 칸 · 사이드도 통째 교체와 같은 초기화(n분 흐름 · `[autofocus]`) · 사이드만 받기 판정 = 요청 헤더(전역 깃발 아님) · node 행동 시험(코드 검수 1 F1 · W1 · W3 · W4)."),
 "c-staff-roster": ("c-staff-roster-request-v2.json", 2,
  "[v3 구현 중 바뀐 것] ① migration 번호 0046 → **0047**(`20261209_0047_staff_work_day` · down = `0046_open_initial_role_grants` — dev 에 먼저 들어온 0046 때문 · 내용 같음 · DAY-SPEC-000 글 「0046」 은 spec-sync 몫) ② 넣기 명령 입력 오류 둘 추가(종료 1 · 안 씀): 같은 계정 id 를 두 이름이 씀 · 사람 칸 0(빈 파일이 그 달 근무표를 지우지 않음) · 직군 값 dict(코드 검수 2 W1 · W2) ③ 출력 문구 = 안 쓴 실행 「넣을 N · 지울 N」 · 쓴 실행 「넣음 N · 지움 N」(SPEC-000 ⑳ dry-run 문구 안) ④ prod 실행 절차 = `runtime/staff_roster.py` 머리말 · `docs/development/deployment.md` 「근무표 넣기 (prod)」(두 원천 합치기 → dry-run → 실행) ⑤ `RosterInputError` 사업 예외 코드 등록(CI 정적 규칙 · 동작 같음). 데이터(이 계약 밖 · 사용자 지시): prod 명동점 12월 근무표 521칸 · dev 데모 근무표 537칸."),
 "d-questionnaire": ("d-questionnaire-request-v3.json", 3,
  "[v4 구현 중 바뀐 것] ① 시술 · 건강 쪽이 둘 다 비면 기본 정보가 마지막 쪽(머리 1 / 2) — 버튼 = [제출] · 누르면 제출(코드 검수 3 W1) ② 쪽 묶음 제목 비교 = 정규화 뒤(NFKC 전각/반각 · 공백 · 「/」 앞뒤 · 끝 물음표 무시 · 결정 ④ 그대로 · 뜻 다른 제목은 시술 쪽 끝 — W3) ③ 생년월일 손 입력 오늘 뒤 · 1900-01-01 전 = 빠진 칸 빨강(달력과 같은 범위 — W4) ④ SNS 아이콘 라이선스 파일 `static/SIMPLE-ICONS-LICENSE.txt`(CC0 · W2)."),
}
def mig(x):
    if isinstance(x, str):
        for a, b in [("2026121x_0046_staff_work_day", "20261209_0047_staff_work_day"), ("revision `0046_staff_work_day`", "revision `0047_staff_work_day`"),
                     ("upgrade 0045 → 0046 · downgrade 0046 → 0045", "upgrade 0046 → 0047 · downgrade 0047 → 0046"), ("downgrade 0046 → 0045", "downgrade 0047 → 0046"),
                     ("migration 0046", "migration 0047"), ("(down = `0045_interpreter_language` ·", "(down = `0046_open_initial_role_grants` ·")]:
            x = x.replace(a, b)
        return x
    if isinstance(x, list): return [mig(y) for y in x]
    if isinstance(x, dict): return {k: mig(v) for k, v in x.items()}
    return x
for n, (src, old, extra) in I.items():
    d = json.load(open(OUT + src)); new = old + 1
    assert d["contract_version"] == old, (n, d["contract_version"])
    assert d["target_delta"][0].startswith("[계약 원천") and d["review_surface"][0].startswith("[계약 원천")
    d["target_delta"].pop(0); d["review_surface"].pop(0)
    d.pop("scope_delta", None)
    d["non_goals"] = [NG_NEW if x in NG_OLD else x.replace(" · SPEC PR #987 머지 — 이 Delivery 밖(사람 gate · 사용자 지시 때).", " — 이 Delivery 밖(사람 gate · 사용자 지시로 12-09 dev · prod 배포 · 명동점 12월 넣기 됨 · SPEC PR #987 main 머지 e6f7191a).") for x in d["non_goals"]]
    d["execution"]["dependencies"] = [DEP_NEW if x == DEP_OLD else x for x in d["execution"]["dependencies"]]
    d["review_surface"] = [x.replace("이 Delivery 도 #987 머지 뒤 재결속", "#987 main 머지 e6f7191a 로 재결속됨") for x in d["review_surface"]]
    if n == "c-staff-roster": d = mig(d)
    d["target_delta"].append(extra)
    d["contract_version"] = new; d["spec_baseline_revision"] = BASE
    d["scope_delta"] = common(old, new) + " 이 묶음: " + extra
    s = json.dumps({k: v for k, v in d.items() if k != "scope_delta"}, ensure_ascii=False)
    assert "미머지" not in s and "[계약 원천" not in s, n
    json.dump(d, open(OUT + f"{n}-request-v{new}.json", "w"), ensure_ascii=False, indent=1)
    print(n, "v", new, "#987:", s.count("#987"))
