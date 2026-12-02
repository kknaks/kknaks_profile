# [reviewer] 문서 2개 검수 — 외부 연동처 공지 · DAY 개발자 안내 ↔ 코드 #318

read-only. 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/reference/2026-12-02-day-write-principles/ext-partner-notice.md` · `day-dev-write-guide.md`. 기준: 코드 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction` `1561f183`(PR #318 · 생성 OpenAPI · `tests/day/test_ext_contract.py`) · SPEC `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec/products/day/20-spec/`.

볼 것:
1. **외부 공지(가장 중요 — 연동처가 이대로 고친다)**: 경로 · 메서드 · 필수 헤더 · 요청 칸 · 성공 응답 꼴 · 오류 코드와 HTTP 상태 · 검사 순서 · `Idempotency-Key` · `GET /writes/{writeId}` 상태 뜻 · 상한 — 하나하나 코드와 같은가. 지운 경로 · 바뀐 응답 빠짐 없나(ext 라우터 전수 대조). **KOS · 내부 구조 말이 새지 않았나**(연동처는 KOS 를 모른다). 비밀 · 고객 정보 없음.
2. **개발자 안내**: 「새 KOS 쓰기를 더하는 법」 의 파일 · 함수 · 단계가 실제 코드 경로와 같은가(따라 하면 되는가) · 잠금 순서 · 상태 · 오류 코드 표 · 파일 지도.
3. 지어낸 글자 · 정책 없음.

리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/review-docs-1-report.md` — 판정 · 틀린 줄(문서 줄 · 코드 근거 · 맞는 값). 완료 보고 두 채널.
