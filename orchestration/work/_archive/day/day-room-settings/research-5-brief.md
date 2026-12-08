# [researcher] 원내 현황 시안 전 조사 — 와이어프레임 · PRD · 근무표 (read-only)

너는 day `researcher` 워커다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/researcher/role.md`(+ 같은 폴더).
작업 워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황`(리포트 1개만). ⚠ 맥락 없음 — 아래가 전부.

## 목적
다음 단계 = **원내 현황 시안**(디자이너 워커). 그 시안이 따를 화면 구조 · 칸 · 동작 · 데이터를 원천 세 곳에서 뽑아 정리한다. **결정하지 않는다** — 원천에 있는 것 / 없는 것 / 서로 다른 것을 가른다.

## 원천(사용자 2026-12-07)
1. **와이어프레임**: https://claude.ai/artifact/2wEBhArH1YYceuy9K5HAqj#page-5caabecdf76f — Artifact 도구 `action: read` 로 읽는다(웹 fetch 아님). 원내 현황 페이지(해시 page-5caabecdf76f)가 중심, 같은 아티팩트의 다른 페이지 중 원내 현황과 이어지는 것(모달 · 오른쪽 사이드 · 직원 상태)도.
2. **근무표**: https://claude.ai/artifact/KsP1xWVEtPfhVZonTefYMn#json — Artifact `read`. ⚠ **실명 데이터** — 리포트(레포 PUBLIC)에 이름 · 전화 옮기지 마라. 구조(키 · 직군 · 날짜 · 휴무 종류 · 계정 매핑 칸)와 개수만.
3. **기능 명세 PRD**: https://manyfast.io/share/E27KO4Q9Pv9Uq9hdZfvWkk49Ev63mom5_kA8vBE28mAj-XSJXcyPivXkiSg7ox7U — 웹 fetch(안 되면 web-fetch 에이전트 · 로그인 필요하면 「접근 불가」로 보고하고 멈추지 말 것). 원내 현황 · 직원 상태 · 스케줄 · 방 관련 기능만.

## 함께 볼 것(이미 정해진 것 — 다시 판정하지 마라)
- `orchestration/work/day-room-board/_RESUME.md` §2(룸 타입 직원 / 고객 / 혼합 · 방 칸 규칙 · 원내 현황 목표 행)
- `orchestration/work/day-room-board/survey-room-type-report.md` §5(칸에 고객 · 직원을 앉히는 데이터 조건) · `survey-impl-report.md` §6(원내 현황이 읽을 값)
- 지금 시안 `orchestration/work/day-room-board/design/hospital-board-v2.html`(평면도만) · 설정 구현 = CENTURION_DAY `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-settings`(브랜치 `kknaksss/day-room-settings` · 읽기만)
- 스케줄 작업: `orchestration/work/day-staff-schedule/_RESUME.md` · `design-1-report.md` · `fake-schedule-2026-12.json`
- 디자인 기준판 `reference/2026-12-03-day-design/`(셸 · 부품)

## 리포트에 담을 것
1. 와이어프레임 원내 현황: 화면 구역(도면 · 방 칸 내용 · 오른쪽 사이드 · 머리 · 필터 · 모달)별 요소 표 — 요소 · 와이어 글자 그대로 · 보이는 조건 · 누르면.
2. PRD 의 해당 기능 목록(번호 · 문장 그대로 요약) ↔ 와이어 요소 대응 · 어긋남.
3. 방 칸 내용 × 룸 타입(직원 / 고객 / 혼합) × 데이터 원천(DAY 테이블 · 칸 · 조건 — 앞 조사 인용) 표. **데이터로 못 채우는 요소**는 「원천 없음」.
4. 근무표 구조 → 원내 현황 「오늘 출근」에 필요한 최소 칸(직원 id 잇기 가능 여부 · 직군 ↔ KOS 직무) · 스케줄 테이블 후보 칸(선택지 + 영향만).
5. 와이어 · PRD · 지금 결정(§2)이 서로 다른 곳 목록.
6. 디자이너에게 넘길 「시안 범위 제안」(장면 목록 S1 ~ · 가짜 데이터 필요 항목) — 결정 아님, 제안.
7. 「사용자가 정할 것」.

## allowed_paths
- `orchestration/work/day-room-board/survey-board-wire-report.md` (리포트 1개 · 와이어 캡처가 필요하면 `orchestration/work/day-room-board/design/wire-*.png` 추가 허용 — 실명 보이면 가림)

## 하지 말 것
코드 · 문서 · 시안 수정 · 커밋. 실명 · 전화 · 비밀값 리포트 금지. 결정 금지.

## 완료 보고 — 문구 변경 금지
> 핸들은 preamble 값이 맞다.
```bash
orca orchestration send --to term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --from term_e566a33b-99c6-474b-84b5-22910100beb7 --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "researcher 완료: 원내 현황 와이어 · PRD · 근무표 조사" --body "요약 / 접근 못 한 원천 / 사용자가 정할 것 / 리포트 경로"
orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[worker_done] researcher 완료 — 원내 현황 조사. 상세는 인박스." --enter
```
- 막히면: `orca terminal send --terminal term_85c0baac-91f4-4ef7-9ef1-5b550c37b566 --text "[질문] researcher: <질문>" --enter`
