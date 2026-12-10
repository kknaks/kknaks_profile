# 사용자 계획(12-09 붙여넣기 · 실명 뺀 사본) — DAY 근무표 테이블 + 12월 명동점 넣기 + 원내 현황 출근 연결

목표: 원내 현황 「출근 = 전원」(DAY-SPEC-011 규칙 6)을 근무표 기준으로. 이번엔 화면 · 수정 UI · 확정 흐름 없음. 다음 주 근무 스케줄 UI 가 테이블을 바꾸지 않고 쓰게 칸을 잡는다.

원천(레포 밖 · 실명 포함 → 레포 · 시험 · 로그 · 리포트에 실명 금지):
- 근무표 `~/.config/day/reference/2026-12-07-staff-schedule/data/myeongdong-schedule-2026-12.json`
- 계정 매핑 `.../data/myeongdong-staff-map-2026-12.json`(이름 31개 → KOS 계정 id 모두 연결 · 6명은 사용자 직접 확인 · 「총괄」 「알바원장」 별칭 · KOS 직군 코디 그대로 한 명 포함)
- 다음 주 UI 기획 `.../plan/manyfast-feature-spec.txt`(근무표 칸 = 근무 · 휴무 · 휴가 · 대체 휴무 · 근무 유형 이름 · 시각 스냅샷)

테이블 `staff_work_day`(직원 × 날짜 한 칸): hospital_id · staff_id · work_date(병원 현지 날짜) · kind(work | day_off | leave | substitute_off) · shift_name text NULL(근무 유형 이름 스냅샷) · start_time / end_time NULL · original_work_date NULL(substitute_off 만) · note NULL(원문 메모) · source(import | manual) · 시간 칸 · deleted_at = 기존 관례(`_columns.Timestamps` · `live_unique`) · 유일 (hospital_id, staff_id, work_date) 살아 있는 행. 이번엔 안 만듦: 근무 유형 마스터 · 월 상태(작성 중/확정).

넣기 명령(`runtime.backfill` 과 같은 꼴 · 수동): `python -m runtime.staff_roster --hospital <uuid> --file <json> [--dry-run]`
- KOS 계정 id → DAY staff = 기존 연결 경로(전수 grep · 새 매핑 금지)
- JSON 에 있는 사람 = kind=work. 쉬는 사람 행 안 만듦(추정 금지)
- note: 없음 → 「종일」 · 오전반차/오후반차 → 「오전 반차」/「오후 반차」 · 오후복반 → 「오후 복지 반차」 · 「11시~18시30분」 → 「직접 입력」 11:00~18:30 · 추가출근 → 「종일」 + note · 반차 시각 비움 · 원문은 note 에 항상
- 다시 돌리면 그 달 source=import 행만 교체 · manual 그대로 · --dry-run = 행 수 · 못 찾은 직원 수만(이름 · id 출력 금지) · 못 찾은 직원 1명이라도 → 안 씀 · 종료 코드 2

원내 현황 규칙 6: 그날 kind=work 행 있으면 그 직원만 출근(기존 거르기 유지: 활성 · 시스템 아님 · 배치 직무) · 0개면 지금처럼 전원 · 자리 비움 · 방 배치 · 나머지 그대로.

순서: dev 최신 fetch · alembic head(현재 0045) → 스펙(000 · 011 규칙 6) → 사용자 확인 → 코드 → dev dry-run · 실행 · 화면 확인 → 배포 범위 사용자 확인.
열린 것: 기획 명세 「확정하면 이 달 근무가 보입니다」 — 이번엔 월 상태 없어서 넣으면 바로 보임 · 다음 주 UI 때 정함.

## 사용자 추가 결정(12-09)
- **dev · local = 데모 근무표를 우리가 알아서 짠다**(KOS 데모 지점 직원으로 가짜 근무표 JSON · 같은 넣기 명령). 실 근무표(명동점 12월)는 prod 용.
- 실 근무표 원천 = 위 `data/myeongdong-schedule-2026-12.json`(비공개 아티팩트 「명동점 12월 공지 · 근무표 · 계정 매핑 · JSON 탭」과 같은 데이터 — 로컬 사본 `artifact/myeongdong-notice-dec.html`).
