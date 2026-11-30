# [frontend] 연락처 입력 칸 — 숫자만 · 국가번호별 - 자동 (SPEC-007 고침 9 · SPEC-008 개정 ① 고침 5)

같은 워크트리 · 미커밋 변경 위. 커밋 금지. BE 가 같은 워크트리에서 서버(normalize_phone · 스키마 · 시험)를 동시에 고친다 — 서버 코드 건드리지 마라.
정본: `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec/products/day/20-spec/spec-007-reservation-detail.md` §3 「연락처 입력 · 보내기 규칙」(국가번호별 묶음 표 · 예시 9줄) · `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec/products/day/20-spec/spec-008-reservation-request.md` 고침 5 · U-A6.

사용자: 「사람이 입력할 때는 숫자만 입력하게 하고 보여 주는 건 - 를 자동으로 · 한국 번호 포함 여러 나라 번호 입력 스타일로」.

- **웹 연락처 칸 전부**(grep 으로 전수): 병원 예약 등록 · 고객 등록 · 에이전시 폼(+ 연락처를 고치는 다른 웹 칸이 있으면 같이). 숫자만 받고(다른 글자 무시) 보이는 값은 국가번호별 묶음에 `-` 자동(입력하는 동안 · 국가번호를 바꾸면 다시 묶음). 보낼 때는 숫자만(서버가 앞 0 을 뺌).
- 묶음 규칙은 **한 곳(공용 함수)** — 화면마다 따로 짓지 마라. SPEC 표에 없는 국가 = 숫자만.
- 글자 지어 넣지 마라(400 글 = 지금 그대로) · 인라인 0 · 손 CSS 0.
- 시험: 화면 시험(칸 렌더) + 묶음 함수 흉내(jsdom) — 82 · 886 · 81 · 86 · 852 · 1 · 61 · 그 밖.

검증: 화면 시험 · 아키텍처 · eslint/prettier 1회.

완료 보고 — preamble 의 `worker_done`(Task · Dispatch ID 그대로) + 아래 (2) 모두.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] frontend 완료 — 연락처 입력 칸 묶음. 상세는 인박스." --enter
```
