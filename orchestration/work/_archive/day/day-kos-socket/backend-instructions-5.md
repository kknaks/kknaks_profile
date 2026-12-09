# backend 추가 지시 5 — 버튼 → 화면 반영 1초 안 (조사 · 설계안 먼저, 코드는 아직 금지)

사용자 2026-12-08 「1초 안으로 다 줄여」. 이번 판은 **읽기 · 측정 · 설계안**만 한다(코드 변경 금지 — 설계안은 SPEC 고침 뒤 구현).
로컬 실물 스택(이 워크트리 `.run/` · 포트 11240 · listener)은 **건드리지 마라.** 로그 · DB 읽기만(`deploy/local.env` 의 DATABASE_URL · schema day_dev).

## 코디 실측 (로컬 DEMO · 오늘)

- 접수 1건(09:32:51 UTC, outbox `recept`): op 생성 51.456 → KOS 성공·confirmed 52.320(0.9초) → **POST /reception 응답 54.015**(2.6초) — 그 사이 `emr schedules` 회차가 이미 돌던 중(skipped ×6 → done 53.782).
- 두 환자 번갈아 조작(09:33:16~28): op 6건 생성 16.7~18.1 → **outbox 한 실행이 ~9초**(18.7 전 시작 → 27.512 `sent 6 confirmed_now 4`) · 그 사이 outbox kick 들은 `skipped: previous run still holds the lock` · `emr schedules` 회차 하나가 4~5초(평소 0.5초).
- 한 명씩 천천히: 0.4~1.0초.

## 사용자가 원하는 것

버튼 → 화면 반영(다음 버튼 가능)까지 **1초 안** — 접수 · 원장 호출 · 시작 연달아 · 점유 이동 · 여러 환자 번갈아 모두.

## 코디가 보는 방향(검증해서 맞으면 설계 · 틀리면 근거로 반박)

1. **소켓 payload 로 그 방문의 쓰기를 즉시 확인**: `updated.schedule` → `mapper.visit` → `outbox.confirm(… {VisitId: NormalizedVisitData})`(조사 리포트 B7 · B9 — 키 동일). 전체 회차(오늘 일정 전부 다시 읽기)를 기다리지 않는다. DB 반영은 확인이 이미 하는 write_stage 적용 범위만 — payload 를 일정 표 전체에 쓰는 것과 구분. 전체 회차는 뒤에서 그대로.
2. **발송 잠금 병원 → 방문(순서 키)**: 다른 방문은 병렬, 같은 방문은 seq 순서. 잠근 채 KOS 네트워크를 기다리지 않게(골라 표시하는 짧은 구간만 잠금).
3. **API 가 회차를 기다리는 곳 제거**: 접수 POST 가 2.6초 걸린 이유를 코드로 찾아라(응답 전에 무엇을 await 하나).

## 할 일

1. 위 실측 구간을 로그 · 코드로 **단계별 시간**으로 쪼개라(KOS HTTP · 다시 읽기 · 잠금 대기 · 회차 · 매출/문진). 계측이 없어 못 쪼개는 구간은 「계측 필요」로 표시하고 어디에 무엇을 찍을지 적는다.
2. 1~3 각각: 관련 코드 전수(파일:줄) · 바뀌는 규칙(SPEC-000 §2.2.x · SPEC-012 R3 「payload 반영 안 함」 등) · 위험(이중 발송 · 옛 스냅샷 덮어쓰기 · 순서 · 실패 시 되돌리기) · 예상 시간.
3. 그 밖에 1초를 넘게 만드는 원인이 있으면 추가.
4. 결론: 1초 안이 되는 최소 변경 묶음 + 구현 단계(WP) 초안.

리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/research-latency-1s.md` · 끝나면 [worker_done] terminal send.
