# [researcher] 원내 현황 시안 구현 가능성 조사 — 화면 요소 ↔ 데이터 원천 (read-only)

너는 day `researcher` 워커다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/researcher/role.md`(+ 같은 폴더).
작업 워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황`(리포트 1개만). ⚠ 맥락 없음 — 아래가 전부.

## 목적
확정된 원내 현황 시안을 **지금 DAY 데이터로 구현할 수 있는지** 요소 하나하나 판정한다. 원내 현황은 **조회 전용 · 실시간** — 이미 갱신되는 데이터로 그리는 게 원칙. 새로 저장해야 하는 것은 최소로 골라낸다.

## 시안(정본)
- `orchestration/work/day-room-board/design/hospital-board-v2.html` — 장면 `#S1` ~ `#S6` · `#S2b` · `#S3` · `#S3b`(브라우저로 열어 본다) + 공용 `design/hb-journey.js` · 데이터 `design/board-data.js` · `design/rooms-data.js`
- 비교 아티팩트 소스 `design/customer-card-compare.html`(③ 제안 열 = 시안과 같은 코드) — 줄 머리의 「조건」 글자가 시안이 가정한 데이터 조건이다.
- 결정 `orchestration/work/day-room-board/_RESUME.md` §2 맨 위 2026-12-07 ~ 12-08 행들(방 칸 직원 = 지금 방에 붙은 사람 · 방 상세 탭 · 시술 = 오늘 받는 것만 · 금액 3줄 상담 대기부터 · 칩 건수 · 고객 탭 = 예약 현황 원내 현황 갈아 끼움 · 자리 비움 · 스케줄 출근 등)

## 코드 · 데이터
- CENTURION_DAY: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings`(브랜치 `kknaksss/day-room-settings` · PR #336 · dev `6536b08f` + 설정 「시술실 관리」 구현 — room_type · grid 칸 있음) — 읽기만. 레포 `AGENTS.md` 먼저.
- 앞 조사(인용 · 다시 캐지 말 것): `survey-room-db-report.md` · `survey-room-type-report.md` · `survey-impl-report.md` · `survey-board-wire-report.md`(같은 폴더)
- DB 필요하면 dev — ssh `day-db` 터널(15432) · read only · 개수만 · 개인정보 금지.

## 조사할 것 — 요소마다 「원천(테이블.칸 · 파일:줄) · 지금 읽는 쿼리 있나 · 판정(있음 / 가공 / 새로 필요 / 원천 없음)」
1. **도면 방 칸**: 방 · 구역 · grid · 룸 타입 · 정원 · 트윈 2칸 · 빈 관리실 · 점유 중(점유 유지) · 귀가 대기 → 접수대기로.
2. **고객 블록**: 한국어 이름 · 국적 · 영문 성명 · 상태 · **상태 n분(그 상태가 시작된 시각)** — KOS 동기화로 단계 바뀐 시각이 오나, DAY 가 바꾼 시각은 어디, 둘 다 같은 칸으로 모을 수 있나.
3. **방에 붙은 직원**(결정 표 규칙): 상담 대기 배정 상담사(`consultation.counselor_id` · KOS 상담메모) · 상담 진행 상담사 + 원장 상담(호출 수락) · 시술 진행 원장 + 시작한 간호/피부관리(`event_log` · `visit_task_staff`) — 각각 KOS 에서 바뀐 경우도 잡히나. 「n분」(상담 중 · 시술 중 시작 시각).
4. **고객 탭(= 예약 현황 원내 현황 갈아 끼움)**: 칩 건수 · 관리실 · 원장 · n분 · 성명 · **금액 3줄을 상담 대기부터**(지금 `AMOUNT_STAGES`) — 바꿀 곳 전부.
5. **방 상세 탭**: 상담(실장 · 원장 · 오더 메모) · **오늘 받는 시술만**(예약 상세 「오늘」 판정 원천 · 상품명 · 진료항목 · 회차 · 상태 · 담당 원장) · 직원(하는 일 n분).
6. **직원 탭**: KOS 직무 묶음 · 직원 상태(상담 중 · 시술 중 · 호출 중) · 위치 · **자리 비움(새로 필요 — 최소 테이블 · 칸 · 쓰기 경로 제안)** · **오늘 출근(스케줄 — 최소 테이블 제안 · 가짜 JSON `orchestration/work/day-staff-schedule/fake-schedule-2026-12.json` 구조 · 실데이터는 KOS 계정 id 매핑 있음)**.
7. **실시간 갱신**: 시술 현황 판이 쓰는 갱신 신호(SSE `board_events` 등)로 원내 현황도 다시 그릴 수 있나 · 어떤 변화가 신호를 안 내나(KOS 동기화 · 결제 등).
8. **구현 표면 목록**: 새 라우터 · 쿼리 · presentation · 템플릿 · JS · migration(자리 비움 · 스케줄) · 예약 현황 원내 현황 바꿀 곳.
9. **원천 없음 / 추정 필요 목록**과 각 선택지.

## allowed_paths
- `orchestration/work/day-room-board/survey-board-impl-report.md` (리포트 1개)

## 하지 말 것
코드 · DB · 문서 · 시안 수정 · 커밋. 결정 금지(선택지 + 영향만). 비밀값 · 개인정보 금지.

## 완료 보고 — 문구 변경 금지
> 핸들은 preamble 값이 맞다.
```bash
orca orchestration send --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_88146d8d-e802-4de0-a858-d39c5ba385b5 --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "researcher 완료: 원내 현황 구현 가능성" --body "요약 / 새로 필요한 것 / 원천 없음 / 리포트 경로"
orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[worker_done] researcher 완료 — 원내 현황 구현 가능성. 상세는 인박스." --enter
```
- 막히면: `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] researcher: <질문>" --enter`
