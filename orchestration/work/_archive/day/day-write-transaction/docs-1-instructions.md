# [researcher · 문서] DAY 쓰기 원칙 변경 — 외부 연동처 공지 · DAY 개발자 안내 2개

너는 day `researcher` 워커다(역할 문서 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/roles/day/researcher/role.md`). 이번 산출물은 **문서 2개**(아래 경로) — 그 밖 파일 수정 · 생성 금지 · 커밋 금지.

## 원천(이것만 근거 · 지어내지 마라)
- 코드 정본: CENTURION_DAY PR #318 `1561f183` — `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction`(읽기만) · `git diff dbd930fb 1561f183`. ext 는 `backend/day/routers/api/ext.py` · `ext_pen_chart.py` · `ext_write_contract.py` · `writes.py` · `schemas/ext*.py` · 생성 OpenAPI(앱을 띄우지 말고 코드 · 계약 테스트 `tests/day/test_ext_contract.py` · `scripts.devtools.contracts` 산출물에서).
- SPEC: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec/products/day/20-spec/`(spec-000 §2.2 · 008 개정 ② · 009 · 003 ㉕ · 007 고침 11 · 002 ㉟)
- 결정: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/_RESUME.md` §2
- KOS 명세: `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/`(API.md · INDEX.md)

## 1. 외부 연동처 공지 — `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/reference/2026-12-02-day-write-principles/ext-partner-notice.md`
읽는 사람 = 차티 등 DAY ext API 를 부르는 외부 개발자. **KOS · 내부 구조 말을 쓰지 마라**(그들은 KOS 존재를 모른다 · SPEC 「ext 는 연결 유무를 모른다」). 담을 것:
- 무엇이 바뀌나 한눈에(깨지는 변경 먼저 · 적용 시점 = 「배포 일정은 따로 알림」 · 날짜 짓지 말 것)
- **깨지는 변경**: `POST /api/ext/reservations` 제거(대신 예약 요청 `/reservation-requests`) · 쓰기 경로의 `X-Ext-Staff-Id` 필수(DAY 직원 uuid · `GET /clinics/{clinicId}/staff` 의 `staffId` · 그 직원이 DAY 에 로그인돼 있어야 함 → 아니면 409 `staff_login_required`) · 쓰기 응답 202 `{writeId, status}` · 펜차트 응답 id 꼴 · 그 밖 코드가 바꾼 응답 꼴
- **새 것**: `GET /api/ext/writes/{writeId}`(상태 네 값 뜻 · 폴링 권장 간격 · 끝나는 시간 상한) · 펜차트 P1 ~ P7(경로 · 요청 · 응답 · `Idempotency-Key`) · 상담 메모 = 그 예약의 상담 카드 메모(빈 글 = 비움)
- 경로별 표: 메서드 · 경로 · 필수 헤더 · 요청 · 성공 응답 · 오류 코드(코드 그대로 · 검사 순서) — **쓰기 경로 전부 + 바뀐 읽기**
- 오류 코드 표(뜻 · 다시 해도 되나)
- 옮기는 법(체크리스트) · 문의처는 비워 둔다(「담당: ___」)
## 2. DAY 개발자 안내 — `.../reference/2026-12-02-day-write-principles/day-dev-write-guide.md`
읽는 사람 = DAY 백엔드 · 웹 · 앱 개발자(사람 · 에이전트). 담을 것:
- 원칙 5줄(SPEC-000 §2.2 정본 링크) · 바뀐 이유 한 단락
- **새 KOS 쓰기를 더하는 법**(코드 경로 그대로): 큐 행(`order_key` · `kind` · `confirm`) · 2xx 뒤 다시 읽기 등록 · DAY 반영 = stage → confirmed 때 · 409 반영 대기 검사 자리 · 잠금 순서(순서 키 → 방문 → 행) · 계정(직원 / 자동 조작 = 시스템) · 연결 없는 병원 갈래 · 파일 쓰기 · 하지 말 것(큐 밖 직접 호출 · 공개 KOS 경로 · DB transaction 쥔 채 KOS)
- 화면 · 앱 쪽 계약: `writeStatus` 네 값 · 6초 대기 · SSE `write_settled` · 앱 `GET /api/writes/{writeId}` 1초 조회 · 토스트 규칙
- 상태 · 오류 코드 표 · 주요 파일 지도(파일:역할)
- 검증: `scripts/check.sh` 필수 · Taut 규칙(한 코드 = 한 예외 등) · verify-day-chart(묶인 함수 바꾸면 절차) · KOS HAR 명세 폴더 먼저 찾기(새 HAR 요청 전)
- 이번 범위 밖 · 다음 작업(예약 상세 · 데스크 수납 DAY 원장 쓰기 · KOS 없는 병원)
- 바뀐 것 목록(삭제된 경로 · 테이블 · migration 0037 ~ 0039)

공통: 한국어 · 표 위주 · 화면 글자 짓지 마라 · 토큰 · 비밀 · 고객 이름 없음 · 확인 못 한 것은 「확인 필요」. 완료 보고 두 채널(subject 「researcher 완료: 문서 2」).
