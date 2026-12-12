# [planner] 해피콜 스펙 고침 1 — 검수 FAIL 1 · WARN 11 반영 (+ 013 링크 한 줄)

**근거**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-doc-happycall-1-report.md` — 지적마다 파일:줄 · 고칠 문장 제안이 있다. 아래 코디 처분이 리포트와 다르면 **아래가 우선**. 결정 정본 `_RESUME.md` §2 에 오늘 행 둘이 더해졌다([해피콜] §4-2 추천 채택 · 검수 코디 기본값) — 다시 읽어라.

| # | 처리 |
|---|---|
| F1 | 리포트 제안 그대로 — 미래 한 건 반영 = `ext_sync.save_visit_snapshot`(고객 행 포함 · 자체 commit) → `apply_schedules` → 판정. 014:208 · 012:72 · :146 · 000:82 ③ · :376 전부 |
| W1 | spec-006 개정 한 줄 + :682 덧붙임(리포트 문장) |
| W2 | spec-012 :26 · :150 (리포트 문장) |
| W3 | OQ-HC-24 기본값 = KOS 삭제와 같게(리포트 문장) |
| W4 | 리포트 문장 그대로(연결 병원 = 확인 뒤 `write_stage.apply` 재생 차이에서 판정 · `happycall_*` 는 `VISIT_TABLES` 밖 · 연결 없는 병원 = `_flow` 뒤 같은 transaction) |
| W5 | FR8 리포트 문장 그대로(작업까지 다 쓴 뒤 판정) |
| W6 | **ⓐ** `id` uuid PK + 부분 유일 WHERE `deleted_at IS NULL` (000 · erd 같이) |
| W7 | **013 도 고친다**: 013:76 링크 = 보이는 첫 탭(「스케줄 조회」 · 「스케줄 등록」 · 「해피콜/리마인드」 순) · OQ-SC-1 에 「레일 보임 = 그 아래 탭이 하나라도 보이면(014 OQ-HC-1 과 한 규칙)」 |
| W8 | **OQ-HC-4 기본값을 「일괄 판정 없음 — 다음 반영부터(소켓 이벤트 · 날짜 열기 때 생김)」로 바꾼다** — 결정 「한 곳」 유지 · FR1 은 그대로 |
| W9 | OQ-HC-25 · 기본값 = 오늘 포함 |
| W10 | 스펙 고칠 것 없음(코디가 _RESUME 행 추가함) · 고객 이름 링크 근거만 「구현 사정(시안 정적 도우미)」 + _RESUME 행으로 |
| W11 | OQ-HC-20 덧붙임 · 기본값 = 그대로 두고 「기한 지남」 |

- `30-work.md` DAY-SPEC-014 행 구현 상태 `draft` → `proposed`.
- 검증: `python3 scripts/lint-pipeline.py --strict` → products/day/ ERROR 0.
- 끝나면 브리프 §9 방식으로 worker_done(subject 「planner 완료: 해피콜 고침 1」).
