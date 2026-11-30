# [planner] SPEC-008 개정 ① 고침 2 — 지정 원장 · 상담사 칸 되살림 + 에이전시 전용 직원 목록 경로

같은 워크트리 · 네 미커밋 변경(고침 1 반영본) 위에서. 커밋 · push 금지.
(앞서 터미널로 보낸 「코디 정정 2」와 같은 내용 + 경로 모양 확정. 이미 일부 반영했으면 아래에 맞춰 마무리.)

## 사용자 결정 (2026-11-28 · 고침 1 의 「칸 뺌」을 뒤집음)

1. **에이전시 폼에 지정 원장 · 지정 상담사 칸을 둔다**(시안 v6 그대로 · AG-F5 「뺌」 → 「넣음」). 근거: 사용자 「원장 · 상담사 정보는 외부 홈페이지에도 있는 정보」 · 「넣어야 하는 거 아니야」.
2. 고를 목록 = **에이전시 전용 새 경로**(사용자 「별도 에이전시 API」 · 이름 제안 예 `GET /api/ext/agency/staff` · 옛 A7 자리) — **토큰만**. 기존 `/clinics/{id}/staff`(키)는 **그대로 · 토큰에 열지 않음**.
   - 응답 = `staffId` · 이름(화면 이름) · 직무 구분(원장 / 상담사)만 · **재직(active) 원장 · 상담사만**.
   - 넣지 않음: 이메일 · 실명(`realName`) · KOS 계정 id · 비활성 직원 · 다른 직무.
   - 근거 칸은 `schemas/ext_directory.py:119-172` `ExtStaff` 대조(리뷰 F-1).
3. 토큰 E1 · E2 의 `doctorStaffId` · `counselorStaffId` = **기존 계약 그대로 받음**(고침 1 의 「무시」 뒤집음 · 목록 밖 · 원장 직무 아님 = 기존 400). 「원장 상담 희망」 = OQ-Q37 그대로(다음 판).
4. ext 오류 코드 표 = A1 ~ A7(새 경로 오류 줄 포함) · 케이스 매트릭스 · 「닫힌 OQ → 고침」 표 · log(고침 2 행 · 고침 1 의 「칸 뺌」은 뒤집음 표시) · 10-decision 결론 줄 · 20-spec 이 맞게.

## 검증

`python3 scripts/lint-pipeline.py --strict` → products/day ERROR 0.

## 완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두. 커밋 · push 금지.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] planner 완료 — SPEC-008 개정 ① 고침 2. 상세는 인박스." --enter
```
