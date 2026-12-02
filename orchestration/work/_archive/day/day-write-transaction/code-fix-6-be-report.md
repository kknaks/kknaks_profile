# code 고침 6 — backend 리포트 (펜차트 P3 `Idempotency-Key` 범위 · 문서 검수 F1)

근거 `review-docs-1-report.md` F1 · 코디 결정 (가) · 커밋 · push 해 PR #318 에 얹기(코디 허락 · 머지 안 함).

## 고친 것

| 곳 | 내용 |
|---|---|
| `backend/day/services/pen_charts.py` `_replay` | 앞 저장 찾기 = **병원 + 키**(예약 조건 뺌 — 유일 인덱스 0040 · SPEC-009 L155 와 같게). 찾은 저장이 **다른 예약**이거나 **다른 본문**이면 409 `idempotency_conflict`(기존 `RequestKeyConflict` · 새 이름 없음). 같은 예약 · 같은 본문 = 처음 결과 재생 |
| 같은 파일 `IntegrityError` 길 | 동시 요청이 유일 인덱스에 걸린 뒤 `_replay` 를 다시 부르므로 같은 판정 — 다른 예약 · 다른 본문 = 409 · 500 없음(이 요청의 저장소 파일은 지움) |

전엔 같은 병원에서 같은 키를 다른 예약에 쓰면 `_replay` 가 못 찾고 → flush 가 유일 인덱스에 걸리고 →
다시 찾아도 못 찾아 `IntegrityError` 를 그대로 올려 500 이 됐다.

## 회귀 테스트 — `backend/tests/day/board/test_pen_chart_request_key.py`

- `test_같은_키를_다른_예약에_쓰면_409_idempotency_conflict` — 차례로 · 둘째 저장 없음.
- `test_같은_키_다른_예약_동시에도_하나만_나머지는_409` — 유일 인덱스(`IntegrityError`) 길 · 500 아님.
- `test_같은_키_같은_예약_다른_본문은_409`.
- 기존: 같은 키 차례로 · 동시(같은 예약 · 같은 본문) = 한 벌 · 키 없음 = 두 벌.
- 고치기 전 코드로 돌리면 새 테스트 2개(다른 예약 둘)가 실패 · 고친 뒤 6 통과.

## 같이 얹은 frontend 파일(코디 지시 · 내용 안 고침)

- `backend/day/static/day.js` · `scripts/frontend/tests/res-detail-refused.test.mjs`(frontend 고침 2) — check.sh 는
  이 두 파일이 있는 상태로 돌렸다(처음 돌던 check 는 그 파일이 바뀌기 전에 시작돼 멈추고 다시 돌림).

## 검증

- **`scripts/check.sh` 전체 통과**(frontend 두 파일 있는 상태 · 시작 09:51 > 파일 수정 09:49): ruff · format ·
  mypy · contracts · Taut · frontend · 테스트 **3623 통과 · 0 실패**(증거 `.local/checks/20261202-095111-20808`).
- 커밋 `9eb5e5a0` — `fix(day): 펜차트 P3 Idempotency-Key 범위를 병원 + 키로 (문서 검수 F1)` · 파일 4(`pen_charts.py` ·
  `test_pen_chart_request_key.py` · `day.js` · `res-detail-refused.test.mjs`) · 끝 `Co-Authored-By` 줄.
- push → `origin/kknaksss/day-write-transaction` · **PR #318 head = `9eb5e5a0`**(머지 안 함).

## 계약 준수

오류 코드 그대로(`idempotency_conflict` 409) · 새 이름 없음 · 동작 = SPEC-009 P3 「병원 + 키 유일」과 같아짐.

## 미결 · 주의점

- 없음(F1 만). 공지 문구(F1 「공지 누락」)는 코디 · 문서 쪽.
