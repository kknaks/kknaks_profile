# planner-fix-3 결과 보고 — 검수 3 FAIL V1 · WARN V2 ~ V5

- 작업: day `planner` · task `task_08d84a75f0e1` · dispatch `ctx_396db3e62151` · 2026-12-01
- 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec`(커밋 · push · PR 안 함)

## 상태: done

| # | 파일 | 고친 것 |
|---|---|---|
| V1 | `spec-002` 규칙 31(머리) | 「(→ 2026-12-01 개정 ㉟ 고침 3 V1 — 줄마다 이력 · DAY 값은 `confirmed` 때 · 4xx 면 저장 안 됨 · 반영 대기 중 같은 방문 저장 = 409 `conflict` · 정본 000 §2.2.5 · 보관 위치 OQ-W-6(WORK) · 충돌 판정 ⓐ ⓑ 그대로)」 |
| V1 | `spec-002` 규칙 32 ① | 「반영 대기 중인 차트 글은 조회가 덮지 않는다」 취소선 → 칸 보호 없앰(개정 ㉟ ⑥) |
| V1 | `spec-002` OQ-84 | 옛 기본값 취소선 → 「최근 저장 = 확인(`confirmed`) 시각 · 실패 = 저장 안 됨(요청 안 = 실패 응답 · 6초 뒤 = SSE `kos_failed`) · 줄 표시 없음」 · 질문 칸의 「§3 재전송 · 실패」 → 000 §2.2.3 |
| V3 | 002 · 007 · 006 · 003 OQ 표 grep(「재전송」 · 「재전송 · 실패」 · 「다시 보냄/보낸」 · 취소선 밖) | **3줄 걸림 → 2줄 고침**: 002 OQ-84(위 V1) · 002 OQ-90 ⓒ 「쓰기 큐 실패 처리(재전송 · …)」 → 「재전송」 취소선 · 4xx = 바로 `failed` · 저장 안 됨. **남김 1**: 002 OQ-09(닫은 OQ 표 「다시 호출의 KOS 호출」) — 「다시 보낸다」 = 재호출 때 KOS `call-tasks-doctors` 를 새로 보내는 동작(재전송 아님). 007 · 006 · 003 OQ 표 = 0 |
| V2 | `spec-009` OpenAPI 「P3 · P6」 줄 · `spec-008` OpenAPI 「언어 · 오더 메모 · 상담 메모 응답」 행 | 409 목록에 `reservation_not_linked`(순서 = 000 §2.2.5) |
| V4 | `spec-000` §2.2.5 ⑥ · `spec-008` 오류 코드 목록 · `X-Ext-Staff-Id` 검사 순서 줄 · OpenAPI 행 | 이름 하나(`reservation_not_linked`) · 뜻 = 「대상(고객 · 예약)이 KOS 와 연결되지 않음」(언어 = 고객 · 메모 · 펜차트 = 예약) |
| V5 | `spec-003` 범위 표(옛 `:161`) · 목록 17(옛 `:1338`) | [다시 시도] 취소선(17 은 행째) |
| 이력 | 000 개정 ⑦ 고침 3 · 002 개정 ㉟ 고침 3 · 003 개정 ㉕ 고침 3 · 008 개정 ② 고침 3 · 009 고침 3 머리말 · `log.md` 한 행 | |

## 검증

```
python3 scripts/lint-pipeline.py --strict → 0 error, 263 warning · exit 0
products/day/ 범위: ERROR 0 · WARN 0 (263 은 전부 타 제품 — 무관)
```

## 미결 · 주의점

- 규칙 31 본문의 「방문 잠금 · transaction → 줄마다 ① 이력 ② DAY 값 ③ outbox」 긴 문장은 통째로 긋지 않고 머리 한 줄이 「① ② 는 이 줄이 이긴다」고 덮는다(브리프 「한 줄」 방향 · 충돌 판정 문장을 살리려고).
