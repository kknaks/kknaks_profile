import json
BASE = "a41bcaec8354124f37a060363d6684ddc6592058"
COMMON = ("2026-12-02 v2 — SPEC PR mediness#977 main 머지(a41bcaec) 뒤 재결속 · baseline = 머지된 main · 「[계약 원천] 미머지 PR」 줄 뗌 · spec-baseline:pending 아님. "
 "코드 검수 1 ~ 3 · QA 1 · 2 · 레드팀 1 · 2 · prod 조사로 바뀐 계약(SPEC 에 반영됨 — spec-sync 1 ~ 5 · 코드 고침 4 ~ 11 · 토스트): "
 "앱 쓰기 결과 조회 `GET /api/writes/{writeId}`(1초 · 180초) · P3 `Idempotency-Key`(키 범위 = 병원 + 키 · 다른 예약 · 다른 본문 = 409 `idempotency_conflict`) · 연결 없는 병원 이번 범위(예약 상세 쓰기 · 예약 요청 [예약 생성] = 503 `kos_unavailable` · 데스크 수납 = `awaiting_desk`) · 빈 상담 메모 보냄 · NUL = 400 · "
 "2xx 뒤 다시 읽기가 읽을 일정(본문에 일정 id 없음 = 방문에 묶인 KOS 일정 · 새 예약 = 묶은 id) · 시스템 계정 = 공유 토큰만(사진 가져오기 · 예약 쓰기 어댑터 · 동시 401 다시 받기 1회) · "
 "밀려남 `call_overtaken`(원장이 KOS 에서 먼저 수락 READY · DONE + 호출 전에 없던 집도의 = confirmed · 미리 붙은 원장 선수락 = unknown 180초 알고 감) · "
 "쓰기 원칙 오류 글자(OQ-W-5 닫음 — `conflict` · `staff_login_required` · `blocked` · `unknown_timeout` · `unsupported` · 500 · 웹 · 앱 같은 글자) · 확정 스레드 「예약 요청」 목록(SPEC-008 개정 ③ · 「확정」 배지). "
 "구현 = CENTURION_DAY#318(dev 스쿼시 032628247c67880438741a20bcece48f74a75e4b · head 3e773f94 · #315 · #316 · #317 한 PR) · migration 0037 ~ 0040 · dev 배포 · dev 펜차트 백필 끝 · prod 대기.")
EXTRA = {
 "a-writes": "[v2] 이 묶음(A 쓰기 원칙 · 큐): 앱 `GET /api/writes/{writeId}` + 앱 응답 `writeId` · 다시 읽기 일정(`write_confirm._linked_schedule` · `reserve` 묶은 id) · 시스템 계정 공유 토큰만 · 밀려남 `call_overtaken`(+ `consultation_overtaken` · `memo_overtaken` 목록 — DAY-SPEC-000 §2.2.6) · 오류 글자 표(§2.2.5) · 연결 없는 병원 범위(§2.2.0) · NUL 400 · 귀가 500 · 방 배정 이름 원천(결함 고침).",
 "b-ext": "[v2] 이 묶음(B ext): ext 쓰기 3종 · 상태 조회 그대로 · 빈 상담 메모 = 비우기로 보냄(데모 확인 · OQ-W-9) · NUL 400 · ext 메모 5,000자 · 언어 64 · 예약 요청 [예약 생성] 연결 없는 병원 = 503 · 확정 스레드 중 링키 쪽 안 읽은 새 글 = 「예약 요청」 목록에 듦(SPEC-008 개정 ③ · 카드 「확정」 배지 · 읽으면 빠짐).",
 "c-pen-chart": "[v2] 이 묶음(C 펜차트): P3 선택 헤더 `Idempotency-Key`(1 ~ 128자 · 같은 키 + 같은 본문 = 같은 결과 · 동시 = 한 벌 · 키 범위 = 병원 + 키 — 다른 예약 · 다른 본문 = 409 `idempotency_conflict` · 검사 자리 = 표 6 뒤 · 7 앞) · 연결 없는 병원 = DAY 만 · DAY-SPEC-009 status stable(2026-12-02).",
}
NG_OLD = "dev → prod 배포 · SPEC PR #977 머지 — 사람 gate."
NG_NEW = "dev → prod 배포(+ 명동점 펜차트 백필 `--stage pen_chart`) — 사람 gate(SPEC PR #977 은 머지됨 `a41bcaec`)."
RS = {
 "a-writes": ("구현 전 데모 확인: OQ-W-11", "[v2 상태] OQ-W-15 = 데모 확인됨(code-fix-1) · OQ-W-11 = 시스템 기기 제한으로 아직(열린 채). 옛 줄: 구현 전 데모 확인: OQ-W-11"),
 "c-pen-chart": ("구현 전 데모 확인: OQ-P8", "[v2 상태] OQ-P8 첫 칸(32 hex 이름) = 데모 확인됨 · 삭제 칸(`delete-visitor-images`) = prod 전 데모 확인(P6 이 기댐) · OQ-W-11 열린 채. 옛 줄: 구현 전 데모 확인: OQ-P8"),
}
for n, extra in EXTRA.items():
    d = json.load(open(f"{n}-request-v1.json"))
    assert d["target_delta"][0].startswith("[계약 원천]") and d["review_surface"][0].startswith("[계약 원천]")
    d["target_delta"].pop(0); d["review_surface"].pop(0)
    d["target_delta"].append(extra)
    d["non_goals"] = [NG_NEW if x == NG_OLD else x for x in d["non_goals"]]
    assert NG_NEW in d["non_goals"]
    if n in RS:
        o, nw = RS[n]
        hit = [i for i, x in enumerate(d["review_surface"]) if x.startswith(o)]
        assert len(hit) == 1
        d["review_surface"][hit[0]] = nw + d["review_surface"][hit[0]][len(o):]
    d["contract_version"] = 2; d["spec_baseline_revision"] = BASE
    d["scope_delta"] = COMMON + " 이 묶음: " + extra
    json.dump(d, open(f"{n}-request-v2.json", "w"), ensure_ascii=False, indent=1)
print("ok")
