# [designer] DAY 관리 · 직원 스케줄 — 시안 v1

너는 **day `designer` 워커**다. 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
  - 역할 문서의 Claude Design / DesignSync 절차는 **이번엔 쓰지 않는다.** 시안 = 기준판 안 **로컬 정적 HTML**. 나머지 규칙(DS 부품만 · 가짜 값 · 문구 지어 넣지 않기 · 커밋 금지)은 그대로.

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-원내현황` (코디 워크트리 · PR 은 코디네이터)

⚠ 너는 맥락이 없다. 이 브리프와 「읽을 것」이 전부다.
⚠ 같은 워크트리에 **다른 작업(원내 현황 · `orchestration/work/day-room-board/`)의 워커가 있을 수 있다.** 그 폴더와 아래 allowed_paths 밖 파일은 읽기만 한다.

## 1. 읽을 것

- **DAY 디자인 기준판**: `reference/2026-12-03-day-design/README.md` 먼저 — 정적 HTML · 에셋(`assets/medikit.css` · `day.css` · `day.js`) · 레일 폴더 규칙.
  - 셸(레일 · 헤더) 기준 화면: `pages/settings/settings-rooms.html`(설정 시안 · 왼쪽 목록 + 본문 + 오른쪽 패널 형태) · `pages/status/reservation-board/reservations.html`(예약 현황 — 달력 팝오버 `reservations-calendar.html` · 오른쪽 패널).
  - **새 레일 「관리」** 는 기준판에 없다. 레일에 「관리」 항목 하나를 더해 `aria-current` 로 그린다(다른 레일 항목은 그대로).
- **데이터(가짜)**: `orchestration/work/day-staff-schedule/fake-schedule-2026-12.json`
  - 12월 명동점 실제 공지의 구조 · 인원 · 휴무 패턴 그대로, 이름만 가짜. `days[].<직군>` = **그날 출근자**, 휴무자 = `roster` − 출근자. `note` = 휴일종류(오전/오후 반만 쉼 — 출근으로 셈). `holidayKinds` = 휴일종류 표(이름 · 쉬는 때 종일/오전/오후).
  - 직군 = 원장 · 실장 · 코디 · 간호 · 관리(피부). 실장의 「총괄」 = 총괄 실장(사용자).
- **지금 엑셀 방식(바꾸려는 것)**: 총괄 실장이 월 달력(월요일 시작) 하루 칸에 **쉬는 사람만** 직군별로 적는다. 이름 뒤 괄호 = 휴일종류(`하린(대휴)` · `윤슬(오후복반)`). 주별 근무일(주 4일 · 5일)과 날짜별 출근 인원을 손으로 센다. 「휴일종류」 표가 괄호 말을 종일/오전/오후로 정한다.

## 2. 무엇을 그리나

목표: 총괄 실장이 엑셀 대신 **한 페이지에서** 월 휴무 스케줄을 짜고 · 보고 · 고친다. 이름을 타이핑하지 않고 **고른다.** 엑셀보다 한눈에 보여야 한다.
**새 스케줄을 짤 때(빈 달)부터** 보여 준다.

화면 = 레일 「관리」 > 「직원 스케줄」 한 페이지:

| 영역 | 내용 |
|---|---|
| 머리 | 월 이동(◀ 2027년 1월 ▶) · [엑셀 올리기] · [엑셀 받기] |
| 휴일종류 고르기 | 칩 줄: 「휴무」(종일 · 괄호 없음) + `holidayKinds` 이름 그대로. 고른 종류로 아래 입력이 들어간다 |
| 달력 (본문) | 월요일 시작 · 하루 칸 = 직군별 **출근/전체** 수 + **쉬는 사람 칩**(종일 휴무 · 반만 쉼을 모양으로 구분) |
| 오른쪽 패널 | 직원 목록(직군별) · 사람마다 **주별 근무일**(주마다 숫자) + 월 근무일 |

입력 두 가지(같은 화면):
1. **날짜 기준** — 날짜 칸을 누르면 그날 직군별 명단 칩이 뜨고(팝오버 · 기준판 팝오버 부품), 칩을 누르면 고른 휴일종류로 쉬는 사람이 된다(다시 누르면 근무).
2. **사람 기준** — 오른쪽 패널에서 한 사람을 고르면 달력에 그 사람의 쉬는 날이 강조되고, 날짜를 누를 때마다 그 사람 휴무가 켜지고 꺼진다. 주별 근무일이 바로 바뀐다.

## 3. 장면 (한 장씩 · 같은 HTML 에서 JS 로 상태 전환도 됨)

| # | 장면 | 데이터 |
|---|---|---|
| S1 | **새 달(2027-01) 빈 스케줄** — 아무도 안 쉼 · 출근/전체 전부 가득 · 주별 근무일 전부 최대 | roster 만 |
| S2 | S1 에서 날짜 칸 하나를 눌러 명단 팝오버가 열린 상태 · 몇 명 휴무 · 하나는 오후복반 | 가짜 |
| S3 | 사람 기준 — 한 사람 선택 · 그 사람 휴무 날 강조 · 주별 근무일 갱신 | 가짜 |
| S4 | **12월 다 짠 달** — `fake-schedule-2026-12.json` 그대로 | 12월 |
| S5 | [엑셀 올리기] 뒤 미리보기 — 읽은 결과가 달력에 들어가고, **모르는 이름 1건 · 모르는 휴일종류 1건**이 표시된 상태(적용 · 취소) | 12월 + 오류 2 |

## 4. allowed_paths — 이 밖은 건드리지 마라

- 새 폴더 `reference/2026-12-03-day-design/pages/manage/` — `README.md` 한 장 + 화면 HTML(`manage-schedule*.html`) + 그 화면 전용 JS/CSS 가 꼭 필요하면 이 폴더 안에만
- 스크린샷: `orchestration/work/day-staff-schedule/design/manage-schedule-S*.png`
- 리포트: `orchestration/work/day-staff-schedule/design-1-report.md`
- **기준판 `assets/` · 다른 `pages/` · `index.html` · `README.md` 수정 금지**(레일 「관리」는 네 화면 HTML 안에서만 더한다. index/README 등재는 코디가 한다)

## 5. 범위 제약 — 하지 말 것

- **새 색 · 새 토큰 · 새 디자인 언어 금지.** 기준판 `medikit.css` · `day.css` 클래스와 기존 부품(칩 · 팝오버 · 패널 · 버튼 · 표)만. 손 CSS 는 배치용 최소 · 목록을 리포트에.
- **화면 문구를 지어 넣지 않는다.** 이 브리프에 있는 글자(관리 · 직원 스케줄 · 엑셀 올리기 · 엑셀 받기 · 휴무 · 휴일종류 이름 · 직군 이름 · 출근 · 주별 근무일 · 월 근무일 · 적용 · 취소)와 데이터 값만. 꼭 필요한데 없는 글자는 넣지 말고 리포트 「사용자 확인」에.
- 그리지 않는 것: 직군별 최소 인원 경고 · KOS 공지 자동 작성 · 저장/확정 흐름 · 권한 · 다른 지점.
- 이름은 데이터 파일의 가짜 이름만. 실명 · 계정값 0.
- 커밋 · push · PR 금지.

## 6. 검증

```
S1~S5 전부 있음(표) · 1440 폭 스크린샷 장면마다 · 날짜별 출근 수가 데이터와 같다(12월 31일 전부 — 계산 스크립트 결과를 리포트에) ·
주별 근무일 합 = 월 근무일 · 오전/오후 반만 쉼은 출근으로 셈 · 새 색 0(기준판 css 밖 색 grep) · 외부 네트워크 요청 0 · JS 예외 0 ·
git status 에 allowed_paths 만
```

리포트(`design-1-report.md`): ① 화면 파일 · 장면 표 · 스크린샷 ② 쓴 기준판 부품 목록 · 손 CSS 목록 ③ 검증 수치 ④ 사용자 확인(지어야 했던 글자 · 기본값으로 그린 곳).

## 7. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 코디handle 이 preamble 과 다르면 preamble 이 맞다.

- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다.
- 끝나면 **아래 두 명령을 모두** 실행한다.

```bash
# (1) 인박스 적재
orca orchestration send \
  --to term_79383d13-5ee3-4502-925a-eebede5b97f5 --from term_8bf489b4-ddc8-4ae6-afc3-0b9afcb9ad27 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch context> \
  --dispatch-id <이 태스크의 dispatchId — dispatch context> \
  --subject "designer 완료: 관리 · 직원 스케줄 시안 v1" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 사용자 확인"

# (2) 직접 주입 — 코디를 깨운다
orca terminal send --terminal term_79383d13-5ee3-4502-925a-eebede5b97f5 \
  --text "[worker_done] designer 완료 — 관리 · 직원 스케줄 시안 v1. 상세는 day-staff-schedule/design-1-report.md" --enter
```

- 막히면 30분 넘게 헤매지 말고: `orca terminal send --terminal term_79383d13-5ee3-4502-925a-eebede5b97f5 --text "[질문] designer(스케줄): <질문>" --enter`
