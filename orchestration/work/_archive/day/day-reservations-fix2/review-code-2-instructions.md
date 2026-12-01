# [reviewer · 코드 검수 2] 고침 1 반영 확인

같은 터미널이면 앞 맥락 그대로. 새 터미널이면 `review-code-1-instructions.md` 부터(같은 폴더). 워크트리 **read-only**.

## 읽을 것
- 네 검수 1: `review-code-1-report.md`(F1 · F2 · W1 ~ W7)
- 코디 결정: `code-fix-1-instructions.md`(이것이 기준 — W2 ① · W3 · W4 · W6 은 받아들임으로 닫음)
- 보고: `code-fix-1-be-report.md` · `code-fix-1-fe-report.md`

## 볼 것
1. F1: architecture 초록(코디 확인 395 passed) · 화면 테스트 분리가 책임별인지 · 근거 표에 SPEC 절이 맞게 붙었는지 · baseline 추가 없음
2. F2: 표 카드 `pending_action` 원천 = 모달 `detail.pending` 과 같음 · 카드 다음 단계 모양 + `보내는 중…` · 확인 / 실패 때 되돌림 · 웹 · 앱 계약 이름
3. W1 409 공용 처리 · 옮기기 409 카드 되돌림 · W2 ② 판정 좁힘(방 지정 실패 · 다른 방에서도 다시 안 만듦) · W3 경고 로그 · W5 `dial_nations`
4. 고치며 새로 생긴 문제 · 다른 층 경로 침범 · 문구 짓기
5. 관문: 코디가 `backend/tests/architecture` 395 passed · be pure 34 passed · ruff OK 확인. infra(DB)는 Docker 무응답 — 돌리지 마라.

## 리포트
`review-code-2-report.md`(같은 폴더) — 판정 · 확인 표 · 새 지적(파일:줄). 완료 보고 두 명령(subject 「reviewer 완료: 코드 검수 2」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448`).
