# [planner] SPEC-008 개정 ① 고침 1 — 1차 검수 FAIL 1 · WARN 8 + 사용자 답

같은 워크트리(`/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec`) · 네 미커밋 변경 위에서 고친다. 커밋 · push 금지.
읽을 것: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/review-doc-1-report.md`(지적 · 파일:줄 · 고칠 방향) · 같은 폴더 `_RESUME.md` §2 2026-11-28 행들.

## 사용자 답 (2026-11-28 · 결정)

1. **(11-28 정정) 지정 원장 · 지정 상담사 칸은 둔다.** 직원 목록을 에이전시 토큰에 **좁혀서** 연다 → F-1 해소 · OQ-Q24 닫음. 에이전시 토큰 응답 = `staffId` · 이름(화면 이름) · 직무만 · **재직(active) 원장 · 상담사만**. 이메일 · 실명(`realName`) · KOS 계정 id · 비활성 직원 = 빼기. 경로는 기존 `/clinics/{id}/staff` 를 토큰일 때 좁히든 A 계열 새 경로로 분리하든 근거와 함께 하나(이름 제안). 키 호출 응답은 지금 그대로. 토큰 E1 · E2 의 `doctorStaffId` · `counselorStaffId` = 기존 계약 그대로(목록 밖 = 기존 400). 사용자 근거: 「원장 · 상담사 정보는 외부 홈페이지에도 있는 정보」. 「원장 상담 희망」 체크는 다음 판 후보 OQ 한 줄.
2. **OQ-Q32 닫음 = 병원 운영에 맡긴다**(DAY 웹 예약 등록 동작은 바꾸지 않음 · 유입 채널이 빈 예약은 에이전시 목록에서 빠짐 — 그대로 적음). SPEC-007 보충은 「필수화 OQ」를 「운영 약속 · 코드 변경 없음」으로.
3. **OQ-Q33 닫음 · ESC 아님**: 유입 채널이 그 에이전시인 예약 = 그 에이전시가 데려온 손님이다(사용자: 「병원이 에이전시 외 손님을 그 유입 채널로 넣을 일은 절대 없다」). 그 에이전시에 자기 손님 정보가 보이는 것은 결정 AQ13 그대로 — ESC 로 올리지 않는다.

## 코디 기본값 (「(코디 기본값)」 표시해서 넣는다)

- W-1: 에이전시 토큰은 고객 id 를 주고받지 않는다 — E1 · E2 본문 `customer.customerId` 무시 · E4 · E5 응답 `customerId` = null. U-A6 이유 글 고침.
- W-2: `Idempotency-Key` 재생 범위 = **같은 호출자**(키 호출 = `agency_id IS NULL` · 토큰 = 같은 `agency_id`). 다른 호출자의 키와 겹치면 409(기존 코드 이름 쓰기).
- W-3: Rule 12 「취소」에 `purchase.status = refunded`(수납 건 전액 환불)도 취소선으로 명시 + 「전액 환불 수납 건의 항목 `adjusted_amount` 실제 값 = **구현 때 실물 확인**」 OQ 새로.
- W-4: Rule 10 ② = `deleted_at` 없는 `visit`(취소 포함) · 노쇼 줄 상태 = 「확정」.
- W-5: `agency_session` 에 `updated_at` · `deleted_at`(`login_session` 과 같은 꼴).
- W-6: A1 순서 = 400(form) → 429(잠김 · 비밀번호 비교 안 함) → 401 → 200.
- W-7: ext 오류 코드 표에 A1 ~ A7 새 코드 줄.
- W-8: ① 예약 없는 스레드 줄 날짜 = 희망 일시(코디 기본값 + OQ 한 줄) ② 확정 스레드 · KOS 예약 취소됨 줄 = 상태 확정 · 금액 「—」(케이스 매트릭스 줄 + 기본값 표시 · Q36 에 묶음).
- OQ 닫기(코디 기본값으로 본문에 적고 OQ 표에서 닫음):
  - Q25 토큰 수명 = access **12시간** · refresh 없음(만료 = 다시 로그인) · 동시 토큰 허용
  - Q26 로그인 실패 한도 = **5회 실패 → 15분 잠김**(계정 단위)
  - Q27 토큰 보관 = `sessionStorage`
  - Q28 기타 상품(`etcetera_product`) = 넣음
  - Q29 스레드 없는 예약 줄 상세 = 예약 요약만(스레드 · 버튼 없음)
  - Q30 목록 상한 · 엑셀 열 = 화면과 같은 열 · 상한 없음(한 달 기본) · 파일 이름은 구현 몫
  - Q31 에이전시 쪽 빨간 점 뺌 · 카드 순서 = 시안 그대로
  - Q34 A5 · A6 = 토큰만(AQ5 를 좁히는 쪽 · 노출 안 늘어남)
  - Q36 = W-8 ② 와 같이
- 남는 OQ = 「원장 상담 희망」(다음 판) · Q35 「방문 전」(구현 때 실물) · W-3 실물 확인 · 문구(OQ-Q04).

## 검증

`python3 scripts/lint-pipeline.py --strict` → products/day ERROR 0. log · 10-decision · 20-spec 이 바뀐 결정(A7 좁힌 직원 목록 · Q32 운영 · Q33 닫음)과 맞게.

## 완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두. 커밋 · push 금지.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] planner 완료 — SPEC-008 개정 ① 고침 1. 상세는 인박스." --enter
```
