# [reviewer_doc] SPEC-008 개정 ① 재검수(고침 1 · 2 반영본)

같은 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec` · **read-only**(파일 수정 · stash · checkout 금지). 리포트 1개만.
읽을 것(절대경로 앞머리 `W=/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request`):
- `$W/day-agency-request-review-doc-brief.md` — 1차 브리프(판정 축 1 ~ 11 · SSOT 그대로 유효)
- `$W/review-doc-1-report.md` — 네(1차) 지적 F-1 · W-1 ~ W-8
- `$W/planner-fix-1-instructions.md` · `$W/planner-fix-2-instructions.md` — 고침 지시(사용자 답 · 코디 기본값 = 정본에 준함). **고침 2 가 고침 1 의 「원장 · 상담사 칸 뺌 · 무시」를 뒤집었다**
- `$W/_RESUME.md` §2 2026-11-28 행들

## 볼 것

1. F-1 · W-1 ~ W-8 이 지시대로 닫혔나(각각 파일:줄)
2. 새 A7 `GET /api/ext/agency/staff`: 응답이 `staffId` · 이름 · 직무만 · 재직 원장/상담사만인지 · 이메일 · `realName` · `kosAccountId` 가 **어디에도** 안 새는지 · 기존 `/clinics/{id}/staff` 키 동작이 그대로인지 · 토큰 E1 · E2 의 staff 값 검사가 기존 계약과 같은지
3. 고침 1 · 2 가 서로 · 다른 절 · log · 10-decision · 20-spec 과 어긋난 곳(뒤집힌 「칸 뺌」 흔적이 남았나)
4. 닫은 OQ 값(Q25 12시간 · Q26 5회/15분 등)이 본문 규칙에 들어갔나 · 남은 OQ(Q35 · Q37 · Q38 · Q39 · Q04)가 정말 열린 것인가
5. 링키에 보이는 변화가 한도 10000 · 스웨거 새 경로 외에 생겼나(생기면 FAIL)
6. `python3 scripts/lint-pipeline.py --strict` → products/day ERROR 0

## 리포트

`$W/review-doc-2-report.md` — 맨 위 판정(PASS / WARN / FAIL) · 표(번호 · 파일:줄 · 무엇이 · 근거 · 고칠 방향) · 1차 지적 닫힘 표.

## 완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두. 파일 수정 · 커밋 금지.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] reviewer_doc 완료 — SPEC-008 개정 ① 재검수. 상세는 인박스." --enter
```
