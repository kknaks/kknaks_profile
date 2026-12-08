# backend — 「도면에서 숨기기」(room.board_hidden · migration 0043)

스펙(PR #980 `76fdf72c`): spec-010 개정 ① · 000 ⑪ · 011 고침 2 · 002 ㊳ 보충 2 · 007 고침 16 · 008 ④ 보충 · 보고 `spec-hb-3-report.md`.
할 것: migration 0043 `room.board_hidden`(bool · 기본 false · sync 밖) · 모델 · 설정 방 저장(D 계열 · 이름/타입/정원과 같이 저장되는 경로에 포함) · 설정 조회(숨긴 방 묶음 데이터) · **`assignable_room()` 에 숨김 제외**(관리실 선택 · 이동 · 점유 이동 · 방별 순 · ext /rooms 한 번에) · 원내 현황 도면에서 제외 · 숨긴 방에 앉은 방문 = OQ 기본값대로. frontend 계약 리포트에. 관련 시험 · ruff · mypy. 스택 건드리지 마라 · 커밋 금지. 보고 `be-hb-3-report.md` · 처음 브리프 §9 두 명령(subject 「backend 완료: 도면에서 숨기기」).
