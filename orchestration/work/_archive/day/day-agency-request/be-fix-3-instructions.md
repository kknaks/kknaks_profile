# [backend] 연락처 서버 일괄 변환 — normalize_phone (SPEC-007 고침 9 · SPEC-008 개정 ① 고침 5)

같은 워크트리 · 미커밋 변경 위. 커밋 금지. FE 가 같은 워크트리에서 화면(day.js · 템플릿 · CSS)을 동시에 고친다 — 건드리지 마라.
정본: `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec/products/day/20-spec/spec-007-reservation-detail.md` §3 「연락처 입력 · 보내기 규칙」 · `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec/products/day/20-spec/spec-008-reservation-request.md` 고침 5(mediness#973 `e08c663a`).

배경: dev 병원 예약 등록 새 고객이 KOS `create-visitor` 400 `InvalidCommandException` 으로 실패(연락처 앞 0 · 사람이 친 그대로). 로컬 e2e 에서 `1055550001` 로 넣으면 KOS 생성 성공 확인(코디 · 데모 지점).

- `normalize_phone`(이름 제안 · policies 쪽 한 함수): 숫자만 남기고 번호 앞 0 뺌 · 국가번호도 숫자만 · 결과 4 ~ 15자 아니면 400(지금 오류 코드 · 글 그대로).
- **쓰는 곳 전수**(grep 으로 입구 전부): 웹 예약 등록 · 고객 등록(새 고객 → KOS create-visitor · 같은 고객 찾기) · ext E1 · E2 `change` · A3 판정 · 앱이 같은 경로면 앱. 판정(같은 고객 찾기 · 재진 판정)도 변환 뒤 값으로 비교.
- ext 스키마 `phone.number` 검사를 넓힘(숫자 · 하이픈 · 공백 · 앞 0 허용 → 서비스가 변환). 링키처럼 이미 앞 0 없이 오면 결과 같음(회귀 시험 1건).
- 저장 · 표시 규칙은 바꾸지 마라.
- 시험: 변환 단위(010-5555-0001 · 공백 · +82 · 앞 0 여러 개 · 너무 짧음/김) · 웹 예약 등록 새 고객 outbox 본문이 앞 0 없음 · ext E1 `010…` 202 · A3 `010…` 200.

검증: 고친 시험 + `test_ext_contract` · `test_agency_flow` · 예약 등록 시험 1회 · ruff.

완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] backend 완료 — 연락처 normalize_phone. 상세는 인박스." --enter
```
