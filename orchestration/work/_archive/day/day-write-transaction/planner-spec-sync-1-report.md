# planner spec-sync 1 결과 보고 — Code PR #318 이 계약에 더한 것 · 범위 확정을 SPEC(#977)에

- 작업: day `planner` · task `task_f84f17865bca` · dispatch `ctx_ae396f90cdf2` · 2026-12-02
- 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` · 커밋 **`f68e5ce8`** push → mediness **#977**(draft · 머지 안 함)
- 코드 정본: CENTURION_DAY PR #318 `1561f183`(읽기만 · `git show`) · 근거 `_RESUME.md` §2(12-02) · `code-fix-4-be-report.md` · `code-fix-5-be-report.md` · `redteam-2-report.md`

## 상태: done

## 넣은 것

| # | 파일 · 자리 | 내용(코드 근거) |
|---|---|---|
| 1 | `spec-000` §2.2.5 새 행 「앱 쓰기 결과 조회」 · `spec-003` 개정 ㉕ spec-sync 1 · U-28 저장 줄 · API 표 새 행 | 앱 쓰기 응답 `writeId`(여권 스캔 늘 · 사진 올리기 · 삭제 · 차트 저장 · 판 조작 전부 — `schemas/{displays,photos,board_charts,board_responses}.py`) · `GET /api/writes/{writeId}`(직원 세션 · 그 병원 · 404 `write_not_found` · ext 와 같은 꼴 · 같은 서비스 — `routers/api/writes.py`) · 앱 1초 · 180초 상한 · 멈춤 = 「반영 중」 그대로(`app/lib/data/write_watch.dart` · 판 · 차트 · 여권 스캔 세 곳) · 여권 반영 대기 `identity` · `photo` null |
| 2 | `spec-009` P3 행 헤더 칸 · 검사 표 아래 「P3 재시도 키」 · 머리말 · `spec-008` OpenAPI 표 펜차트 행 | `Idempotency-Key` 선택 · 1 ~ 128자 · 같은 키 + 같은 본문 = 처음 저장 결과(같은 `writeId` · 서명본 id · `status` = 그 쓰기의 지금 결과 · 처음 `failed` 면 `failed`) · 다른 본문 = 409 `idempotency_conflict` · 동시 = 한 벌(병원 + 키 유일 · migration 0040) |
| 3 | `spec-000` §2.2.0 표 칸 + 새 줄 「연결 없는 병원 — 이번 범위」 · §2.2.9 머리 「모두 DAY 만」 고침 · §2.2.5 연결 없는 병원 행 · `spec-007` 고침 11 spec-sync 1 · 케이스 새 행 · `spec-008` 예약 생성 행 503 · 머리말 | DAY 만 = 현황판 · 사진 · 공지 · 여권 · 메모 · 펜차트(코드에서 연결 없음 갈래 확인: `customer_visit_memos` · `ext_writes` · `passport_scan`). **예약 상세 쓰기 + 예약 요청 [예약 생성] = 503 `kos_unavailable`**(`reservation_write_base.vendor_of`) — 다음 작업 「DAY 원장 쓰기」 |
| 4 | `spec-000` §2.2.6 상담 메모 행 · OQ-W-9 · §2.2.5 새 줄 「이상한 입력」 · `spec-008` 새 줄 「입력 규칙」 | 빈 상담 메모 = KOS 가 비움(데모 · 고침 4 M3) · 첫 상담 없음 + 빈 글 = 만들지 않음 · NUL(`\x00` · `%00` · `\u0000`) = 400 `invalid_request`(`session.reject_nul` · 웹 · 앱 · ext · 공개 문진 · multipart · 웹소켓 제외) · ext 메모 5,000자 · 언어 64자 |
| 5 | `spec-000` §6 새 OQ-W-17 ~ W-20 | W5 개인정보 고치기 · W6 새 고객 · W7 여권 사진 등록 = 「KOS 명세와 다름 · 이번 변경 전부터의 꼴 · dev 확인 필요」 · W8 `get-consultation` = 「명세엔 없음 · 데모 확인됨」 |
| 6 | `log.md` 한 행(2026-12-02 · spec-change · #977 · Code PR #318) | |

frontmatter: 000 · 003 `sources` 첫 줄에 #318 `1561f183` · 000 · 003 · 007 · 008 · 009 `last_updated` 2026-12-02. status 는 그대로(009 draft).

## 브리프와 다르게 적은 것 (코드가 정본)

1. **데스크 수납은 503 이 아님** — 코드 `services/consultation_checkout.py` `_register`: 연결 없음(또는 방문 · 고객 KOS id 없음) = 시술권 등록을 보내지 않고 등록 상태 `awaiting_desk` · 사유 「이 방문의 CRM 연결을 확인해 주세요」. 브리프 「503 `kos_unavailable` 유지」 대신 이 동작을 적었다(DAY 만 갈래가 아니라는 뜻은 같음 · 다음 작업).
2. **「예약 상세 쓰기 15개」 수** — 코드에서 `vendor_of` 를 지나는 사용자 쓰기는 11개(접수 · 상담 대기 · 상담사 · 상담실 · 시술 대기 · 오더 메모 · 귀가 · 일정 변경 · 담당의 · 취소 · 예약 등록) + 예약 요청 [예약 생성] = 12. 수는 적지 않고 이름 목록만 적었다(레드팀 2 W4 의 「호출 14곳」은 내부 함수 포함 수).

## 넣지 않은 것 (브리프 범위 밖 · 코디 판단)

- 고침 5 L9: pending 600초 → `failed(unknown_timeout)` · 408 · 429 = `unknown` — 코드엔 있음 · 「SPEC §2.2.3 표는 코디 spec-sync」로 남겨진 항목. 이번 브리프 6항목에 없어 넣지 않음.
- H5 여권 칸 큐 암호화 · M4 메모 버전 검사(409) · M13 새 예약 `bookKey` · M14 409 `reservation_not_linked`(현황판 · 차트) — 이미 SPEC 뜻 안이거나 내부 구현이라 손대지 않음. 필요하면 다음 spec-sync.

## 검증

```
python3 scripts/lint-pipeline.py --strict → 0 error, 263 warning · exit 0
products/day/ 범위: ERROR 0 · WARN 0 (263 은 전부 다른 제품)
git push → origin/kknaksss/day-write-transaction-spec = f68e5ce8 (6 files · +41 −14)
```

## 계약 준수

products/day/ 만 · 코드 수정 없음(CENTURION_DAY `git show` 만) · 새 정책 · 화면 글자 짓지 않음(인용 글자는 코드에 이미 있는 것) · KOS 호출 없음 · PR 머지 안 함.

## 미결 · 주의점

- 브리프 §9 의 「커밋 · push · PR 하지 마라」(공통 문구)와 본문 「커밋 · push 해서 #977 에 얹어라」가 엇갈림 → 본문(이 작업 지시)을 따라 커밋 · push 함.
- #317 은 여전히 `spec-baseline:pending`(SPEC-009 가 main 에 없음) — #977 머지 뒤 재결속.
