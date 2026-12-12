# day-happycall-schedule 직원 스케줄 스펙 결과 보고 (planner)

## 상태: done (커밋 · push 안 함 — 워크트리 변경만)

## 수행 내용 — 바뀐 파일
- 새: products/day/20-spec/spec-013-staff-schedule.md (DAY-SPEC-013 · DAY-DOC-17 · draft)
- spec-000 개정 ㉕ — staff.team · staff.rank(DAY 소유 · KOS 안 덮음) · work_shift_type.group 6값(half/welfare_half → _am/_pm) · 새 칸 kind · 「직접 입력」 기본 행 뺌(소프트 딜리트 · 기본 8) · staff_work_day 쓰기 = 확정본만 · source += schedule · 넣기 명령 · 데모 근무표 은퇴(취소선) · 새 표 8 (schedule_month · schedule_version · schedule_version_cell · schedule_draft · schedule_draft_cell · schedule_draft_base · schedule_conflict · schedule_share — 칸 · 타입 · 제약 · 유일 키) · §2.2.0 · §2.2.7 · §1 주제 표 · job_role_permission · OQ-00-10~12 닫음 · 00-9 일부
- spec-011 고침 7 — 출근 = 확정본(규칙 6 판정 그대로) · OQ-HB-16 닫음 · 1차 범위 · 데이터 · 케이스 · 배포 메모
- spec-010 개정 ⑦ — 설정 탭 넷째 「근무 설정」 · 직원 팀/직급 = 013 소관
- spec-002 개정 ㊺ — 권한 키 표에 `schedule` view(OQ-SC-1 기본값 · 모든 직무)
- 20-spec.md(In Scope · Bundle · List · 읽는 순서 · OQ 링크) · 30-work.md(Spec Coverage 1행 · Delivery 미발행) · log.md(1행) · 40-architecture/erd.md(관계 · 표 8)

## grep 표 (바뀐 사실 → 자리)
| 패턴 | 자리 | 처리 |
|---|---|---|
| staff_work_day · work_shift_type · 넣기 명령 · staff_roster | spec-000 §3 04 표 2개 · 넣기 명령 · 데모 근무표 · §2.2.0(:313) · §2.2.7(:463) · §1 표(:231) · §6 OQ-00-9~12 | 개정 ㉕ |
| 근무표 · 출근 | spec-011 :30(고침) · :63 · :278 · :310-316 · :329 규칙 6 · :345 배포 · :370 OQ-HB-16 | 고침 7 |
| 근무표 | 20-spec.md :49 · :132 | 갱신 |
| 근무표 안내(RB-07 · R15) | spec-006 :50 · :161 · :876 · :880 · spec-007 :186 · :216 · :1659 | 그대로(범위 밖 결정) |
| 근무 스케줄(원장 목록 v2) | spec-002 :208 · :215 | 그대로(다른 주제) |
| 직무 권한 · 설정 탭 | spec-010 :102 · :179 · :255 · spec-002 §3 키 표 | 010 ⑦ · 002 ㊺ |
| 레일 · menu.py | spec-006 :554 · spec-011 :266 · 003/004 레일 = 앱 | 바뀌는 사실 없음 |
| PROD_HREFS · board_only · 근무 설정 | 스펙 0건(코드만) | 013 Placement 에 새로 적음 |
| 직원 설정 화면 | 소관 스펙 없음(코드만) | 013 §2 「직원 설정 — 팀 · 직급」 |

## 검증
- python3 scripts/lint-pipeline.py --strict → 0 error · exit 0 · products/day WARN 0 (전체 WARN 263 = 다른 제품 기존)

## 시안 ↔ 결정 차이 (결정 우선)
1 보는 사람 셀렉트 없음(로그인 직원) 2 실장·코디 팀장 = 가짜 team_lead → 직급 칸 3 팀 = kos_role 묶음 → 팀 칸(처음 값만 KOS 이름) 4 CSS 앵커 → placePop 5 dev 에셋 → e10ee459 hospital-board.css 6 근무 유형 표 보기 전용 · 가짜 시각 → 운영이 시각·순서·기본값 고침(고치는 UI 시안 없음 = OQ-SC-9) 7 유형 순서 휴무·대휴·휴가 → DB 순서 그대로(운영이 바꿈) 8 grp on/am/pm/off → 묶음 6값 9 설정 탭 = 기준판 7탭 → 지금 코드 탭 줄 넷째 10 12월 확정 v2·휴가 섞임(가짜) → 변환 v1 · 빈 칸 = 휴무 · 직접 입력 → 종일 11 직원 설정 팀/직급 = 시안 없음(결정 단어로 칸 이름)

## OQ (기본값 · spec-013 §5) — 사용자 확인 권장 굵게
**SC-1 메뉴 키 `schedule` view 새로(모든 직무) + 팀/총괄/대표만 화면** · **SC-2 팀원·대표 = 조회만 · 등록 탭 = 팀장·부팀장·총괄만** · SC-3 원장팀 팀장 직급도 등록 편집 없음 · SC-4 팀장·부팀장 작업본 공유 · **SC-5 등록 대상 달 = 다음 달부터 미확정 가장 이른 달** · SC-6 확정본 없는 달 조회(문구 비움) · SC-7 명단 순서 직급→이름 · SC-8 명단 변동 · **SC-9 근무 유형 고치는 UI 시안 보강 필요 · 「기본값」 뜻** · SC-10 줄임 글자 · SC-11 「종일」 = 이름으로 찾음 · **SC-12 같이 볼 팀 처음 값(총괄 = 네 팀 · 팀 = 없음)** · SC-13 병합 표시 지우는 때 · **SC-14 충돌 팝오버 「처음 제출 v1」 글자** · SC-15 미저장 떠남 = 버림 · SC-16 지난 날 수정 됨 · **SC-17 저장/409 안내 글자(시안 없음 · 비움)** · SC-18 시각 NULL 비움 · SC-19 대표원장/총괄원장/총괄실장 뱃지 원천 · SC-20 직원 목록 열 없음 · **SC-21 총괄원장 처음 직급 = 팀원** · SC-22 직급·팀 조합 안 막음 · **SC-23 prod 변환 대상 밖 import 행 지움** · SC-24 직접 입력 근무 앞으로
- planner 제안(결정에 직접 없음 · 확인 권장): KOS 직무 이름 → 팀/직급 처음 값 표(OWNER·대표원장 → 원장/대표 · 총괄실장·상담총괄실장 → 실장/총괄 등) · enum 값 이름 · 경로 · 오류 코드(이름 제안) · 변환 명령 이름 `runtime.schedule_convert`

## 12월 변환 확인 수 (spec-013 §3)
dev --dry-run: 살아 있는 행 537 = W + X · 직접 입력 → 종일 1 · 못 찾은 유형 0 → 실행 뒤 그 달 행 = A×31 · 전부 source schedule · work = W · day_off = A×31−W · 확정 v1 하나. prod = 나중 배포 때 같은 절차 · 런북 521 과 비교 · 사용자 보고 후 실행.

## WP 나누기 제안 (Issue · work 파일 안 만듦)
- BE-1 migration · 모델: staff.team/rank + 처음 값 · work_shift_type group 6값 · kind · 직접 입력 소프트 딜리트 · source schedule · 표 8 · 권한 키 데이터 migration · 직원 동기화/로그인이 두 칸 안 덮기 · 새 직원 처음 값
- BE-2 스케줄 서비스 · 라우트: 조회/등록 읽기 · 팀 저장/제출 · 총괄 초안 · 3방향 병합 · 확정/조회 저장 → staff_work_day · 서버 검사 · 잠금
- BE-3 은퇴 · 변환 · 메뉴: runtime.staff_roster · seed_demo_roster 지움 · runtime.schedule_convert · menu.py 레일 「관리」·탭 · PROD_HREFS/board_only/login prod 갈래 지움 · 설정 탭 「근무 설정」 · 근무 설정 쓰기 · 직원 상세 팀/직급 쓰기
- FE-1 스케줄 화면(새 JS 모듈 · styles 새 파일 · 잔디 · 칠하기/끌기 · 팝오버 placePop · 패널 · 출근 인원 · 오른쪽 출근일/상세(day-hb-*)/제출/충돌 · 바뀐 칸만 갱신)
- FE-2 근무 설정 화면 · 직원 상세 팀/직급 칸
- (선행) OQ-SC-9 시안 보강 · OQ 확인 → BE-1 → BE-2·BE-3 병렬 → FE-1·FE-2 → dev 변환 · e2e

## 미결·주의점
- 직원 설정 화면을 소관하는 스펙이 없음 → 팀/직급 칸 계약은 013 에 둠
- spec-002 는 브리프 목록 밖이나 키 목록 정본(「이 표 한 곳」)이라 ㊺ 로 한 줄 넣음(OQ-SC-1 이 뒤집히면 되돌림)
- 해피콜/리마인드는 「관리 레일에 뒤에 탭을 붙임」 한 줄만
