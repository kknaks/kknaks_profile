# day-happycall-schedule 해피콜/리마인드 스펙 결과 보고 (planner)

## 상태: done (커밋 · push 안 함 — eb82f4e9 위 워크트리 변경만 · spec-013 diff 0)

## 바뀐 파일 · 개정
- 새: products/day/20-spec/spec-014-happycall.md (DAY-SPEC-014 · DAY-DOC-18 · draft)
- spec-000 개정 ㉖ — §3 03 새 표 5(happycall_type · happycall_cycle · happycall_type_item · happycall_line · happycall_line_task — 칸 · 타입 · check · 살아 있는 유일 키) · §2.2.0 DAY 전용 쓰기 · §2.2.3 「소켓 미래 날짜 = 한 건 다시 읽기」 · §1 주제 표 · §6 OQ 포인터
- spec-012 고침 8 — R3 미래 날짜 이벤트 = 그 일정 한 건 KOS 다시 읽기(stage_visit_snapshot · worker 태스크) · 1차 범위 · R6(재연결 = 오늘만) · 하지 않는 것 「1건 재조회」 → 오늘만 · FR 2 · 6 · 케이스 2줄 · last_updated
- spec-002 개정 ㊻ + 규칙 35 한 줄 — 귀가 대기 / 취소 ↔ 해피콜 줄
- spec-007 고침 26 — 예약 등록·변경·취소 · [귀가 처리] → 사본 반영 → 리마인드 · 해피콜 줄
- 20-spec.md(In Scope · Bundle · List · 읽는 순서 · OQ) · 30-work.md(Spec Coverage 1행) · log.md(1행) · erd.md(관계 · 표 5)

## grep 표
| 패턴 | 자리 | 처리 |
|---|---|---|
| procedure_done · 귀가 대기 | spec-002 규칙 35 · 개정 목록(167히트 — 판 동작 서술) · 006 · 007 · 003 · 011 | 002 ㊻(생성/지움 한 줄) · 나머지 판 동작 불변이라 그대로 |
| apply_schedules | spec-002 :1444(규칙 40 — 다른 주제) · 006 :592 · :633(동기화 단계) · 012 :312 | 012 고침 8 · 나머지 그대로 |
| stage_visit_snapshot · schedule_signal_confirm | 스펙 0건(000 ⑱ C 는 서술로만) | 000 ㉖ · 012 고침 8 에 이름으로 적음 |
| 소켓 · 1건 재조회 · 재연결 | 012 R3 · R6 · 1차 범위 · 하지 않는 것 · FR2 · FR6 · 000 §2.2.3 | 고침 8 · ㉖ |
| 예약 상태 · 취소 · 노쇼 | 007 W 표(쓰기 큐) | 007 고침 26(화면 불변 · 사본 반영에서 줄 처리) |
| 고객 목록 · CUSTOMER_TABS · 고객 레일 탭 | 소관 스펙 없음(코드만 · 000 은 KOS get-visitors 만) | 014 Placement 에 둠 |
| 관리 레일 | spec-013 · 010 ⑦ · 002 ㊺ | 013 손대지 않음 · 014 가 탭 붙임 |
| treatment_item · visit_task | 000 표 정의 · 002 · 006 | 참조만(바뀌는 칸 없음) |
| 해피콜 · 리마인드 | 013(「뒤에 탭 붙임」 한 줄) | 그대로 |

## 검증
- python3 scripts/lint-pipeline.py --strict → 0 error · exit 0 · products/day WARN 0 (전체 263 WARN = 다른 제품 기존)

## 시안 ↔ 결정 차이 (결정 우선)
1 관리 탭 「직원 스케줄」 → 「스케줄 조회」·「스케줄 등록」(013) 다음 「해피콜/리마인드」 2 타입 필터 = 해피콜 이름 목록 → 전체·해피콜·리마인드 3 타입 칩 = 이름 → 이름 · 주기 글자 4 기간 = 날짜 안 온 줄 포함 → 연락 날짜 ≤ 오늘만 5 목록에 리마인드 줄 없음 → 같은 목록 6 상담실장 「—」 → 「없음」 7 고객 이름 = href 없는 버튼 → 링크+가로채기 8 목록 가짜 데이터 「매일 a~b」 → 주기 = 숫자 여럿 9 발송 = 가짜 → 로그인 직원·서버 시각

## 리마인드 「사라짐 → 되살림」 규칙(브리프 주의점)
- 창 밖 사라짐 표시(apply_schedules 끝 · reconcile_absent_visits)는 줄을 안 건드림 · KOS 삭제(v.deleted) · canceled · no_show 만 안 보낸 줄 소프트 딜리트 · 사라진 동안은 목록 조건(방문 살아 있음)으로 빠짐 · 되살아나면 「reserved = 판정」 규칙으로 안 보낸 줄 날짜만 맞춤 → 지웠다 다시 생기지 않음

## 표 다듬기
- HAPPYCALL §5 「사유(줄 ↔ 종류)」 표 뺌 — 멱등 (방문, 주기) 결정으로 줄이 주기 · 종류를 바로 가짐 · 화면 「같은 날 여러 종류 한 줄」은 조회 묶음(방문, 연락 날짜)
- 적용일 = happycall_type.active_since(만들 때 · 켤 때)

## OQ (spec-014 §5 · 기본값) — 확인 권장 굵게
**HC-1 권한 · 관리 레일 보임(013 OQ-SC-1 과 맞물림)** · HC-2 구분 바꿈 · HC-3 리마인드 끔 · **HC-4 리마인드 새로 켤 때 기존 미래 예약 일괄 판정** · HC-5 선택 0개 저장 · HC-6 삭제 확인 글자 · **HC-7 귀가 대기 없이 completed** · HC-8 · HC-9(D6) · HC-10(D4) · HC-11 순서·같은 이름 · **HC-12 표기명 원천** · HC-13 · **HC-14 리마인드 D+n 뱃지** · **HC-15 리마인드 시술명** · HC-16 상담실장 콤보 · HC-17 체크 끄기 권한 · HC-18 시술 내역 범위 · HC-19 · **HC-20 이미 지난 리마인드 날짜 = 안 만듦** · HC-21 날짜 없는 이벤트 · HC-22 실패 글자 · **HC-23 방문일 달력 미래 막힘 → 리마인드는 오늘 화면에서만**

## WP 나누기 제안 (Issue · work 파일 안 만듦)
- BE-1 migration · 모델 · 설정 API: 표 5 · 종류 CRUD · 저장 검사 · 끔/삭제 처리 · 진료항목 목록/검색 쿼리
- BE-2 해피콜 생성: on_discharge 함수 + 입구 셋(apply_schedules · _flow · write_stage.apply) · 되돌림 지움 · 멱등 시험(같은 방문 두 번 · 확인 재생)
- BE-3 리마인드 생성 + 소켓: apply_schedules 앞뒤 비교(새 · 날짜 · 취소/노쇼/삭제 · 사라짐 무시) · 판정(희망 시술 · 작업) · 리스너 미래 날짜 → worker 한 건 다시 읽기(stage_visit_snapshot) · 012 케이스
- BE-4 고객관리 조회 · 체크 · 방문 상세 조회 · 고객 레일 탭(CUSTOMER_TABS · web.py:428 분기) · 관리 레일 탭
- FE-1 설정 화면 · 모달(주기 태그 · 진료항목 찾기 · 보기 탭)
- FE-2 고객관리 목록 · 필터 · 체크 · 사이드(기간 요약 · 상세 = hospital_board_detail 마크업)
- 순서: BE-1 → BE-2 · BE-3 · BE-4 병렬 → FE-1 · FE-2 · 013 의 관리 레일(BE-3 스케줄)과 menu.py 충돌 주의

## 미결·주의점
- 고객 목록 · 고객관리 소관 스펙 없음 → 014 에 둠
- 013 OQ-SC-1(관리 레일 = schedule 키 · 팀/총괄만)과 014 OQ-HC-1(레일 = 보이는 탭 하나라도) 맞물림 — 013 본문은 안 고침 · 코디 판단 필요
- 012 는 status stable — 고침 8 로 계약만 바꿈(status 그대로)
