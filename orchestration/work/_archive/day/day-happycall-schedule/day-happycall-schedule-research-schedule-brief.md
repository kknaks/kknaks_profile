# [researcher] 직원 스케줄 — 구현 가능성 조사 (dev 최신 위)

너는 **day `researcher` 워커**다. **앞 맥락이 없다** — 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜` (코디와 같은 트리 — **다른 researcher 워커(해피콜)도 같은 트리에서 조사 중**. 리포트 파일 1개 외에는 아무것도 만들거나 고치지 마라)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

**코드 기준 = CENTURION_DAY `origin/dev` `e10ee459`** (12-11 #369 프론트 리팩터 머지 — 웹 JS 가 ES 모듈 + Rollup 생성물로 바뀌었다). canonical `/Users/kknaks/git/CENTURION_DAY` 는 사용자 체크아웃이다 — **checkout · pull 금지.** `git -C /Users/kknaks/git/CENTURION_DAY show e10ee459:<경로>` · `git grep <패턴> e10ee459 -- <경로>` 로만 읽는다. 루트 `AGENTS.md` 를 먼저 읽어라.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/STAFF-SCHEDULE.md` ← **정본 · 구현 인계.** §3~§5 는 사용자와 닫혔다 — 바꾸자고 제안하지 마라. 설계에 문제가 보이면 「정할 것」에 적는다. §7(DB 와 맞출 점) · §8(열린 것)이 이번 조사의 출발점.
- 시안: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/pages/manage/schedule/` (`README.md` · `schedule.html` · `schedule.js` · `schedule-data.js` · `work-settings.html`)
- 앞 작업 기록: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-schedule/_RESUME.md` §3 · `research-1-report.md` · `design-1-report.md`(실측)
- 근무표 원천 작업(12월 근무표 521 · `staff_work_day` 를 세운 작업): `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-status-fix1/` · 회고 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/para/projects/company/day/log/2026-12-10-day-status-fix1.md`
- KOS HAR 모음(KOS 경로 근거가 필요할 때): `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/INDEX.md` 「KOS 경로 → HAR」

**기대는 개념**
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/para/areas/concept/db/as-of-visibility.md` — 「확정본 / 제출본 / 작업본」 중 누가 무엇을 보나를 테이블로 볼 때.

## 2. 배경

직원 스케줄 시안 v2(수정 14 마지막 판)가 닫혔다. 이제 스펙 → WP → 구현으로 간다. 그 전에 **「지금 dev 코드 · DB 위에서 이 설계가 구현 가능한가」**를 확정한다. 결과는 기능 단위 **「그대로 됨 / 새로 만들어야 함 / 막힘」** 표다. STAFF-SCHEDULE.md §8 열린 것을 사용자가 고를 수 있게 코드 사실을 모은다(결정은 하지 않는다).

## 3. 계약

해당 없음(조사).

## 4. 질문 — 답할 것 (우선순위 순)

**Q1. 지금 있는 근무표 코드 전수** — `staff_work_day` · `work_shift_type` · `staff.interpreting_languages` 를 **쓰는 곳 · 읽는 곳을 전부 grep 으로 센다**(모델 · 마이그레이션 · 서비스 · 라우터 · 템플릿 · JS · 앱 · 시드/적재 스크립트). 12월 근무표 521 은 무엇으로 넣었나. 근무표를 보여 주는 화면 · API 가 이미 있나. KOS 에서 근무를 받거나 KOS 에 쓰는 경로가 있나.
- 결론: 확정 스케줄이 결국 `staff_work_day` 에 써져야 하는가 — 그 테이블을 읽는 기능(원내 현황 · 호출 · 근무자 표시 등)이 무엇인지

**Q2. 상태 · 버전 모델과의 차이 (STAFF-SCHEDULE §4)** — 팀 작업본 · 제출본(버전) · 총괄 초안 · 확정 버전 · 3방향 병합 · 같이 볼 팀 설정. 각각 지금 DB 에 담을 칸이 있나 / 없나. 「빈 칸 = 행 없음」 규칙이 버전 · 병합(빈 칸도 하나의 값)과 부딪히는 곳.

**Q3. 팀 · 직무 · 보는 사람 권한** — 시안의 다섯 팀(실장 · 코디 · 간호 · 피부관리 · 원장 등 — 시안 `TEAMS` 확인)이 DAY 직무 · KOS 역할의 무엇에 대응하나. **팀장 · 총괄실장 · 부팀장의 실제 출처**(§8-1) — KOS 역할명 · DAY 직무 · 태그 어디에 있고 dev DB 에 실제 몇 명씩인가(**dev 만 · SELECT 만**). 「직무 권한」 설정이 메뉴 · 버튼 권한을 막는 방식(코드 근거) — 「총괄만 [수정] · 팀장은 자기 팀 편집」을 그 장치로 낼 수 있나.

**Q4. 근무 유형 (§8-5)** — `work_shift_type.group` 값 · 시각 칸 · dev 실제 행. 시안 `KINDS` 여덟(오전/오후 반차 · 복지 반차 · 대체 휴무 등)과 1:1 로 맞춰 보는 표.

**Q5. 화면 자리 · 부품 (리팩터 뒤)**
- 레일 「관리」가 dev 에 있나(시안은 관리 레일 › 헤더 탭 `스케줄 조회` · `스케줄 등록`) · 레일 · 탭 정의 위치 · 설정 레일 탭 줄(`근무 설정` 자리)
- 시안이 `assets/dev-62ae72a5/` 에서 빌린 원내 현황 부품 `day-hb-*` 이 #369 뒤 어디 있나(CSS · JS 모듈) · 새 화면 JS 를 넣는 규칙(ES 모듈 원본 · Rollup 생성물 · 레포 문서 근거)
- 이 화면이 앱(Flutter)에도 나오나 · 웹 화면을 앱이 웹뷰로 여는 경로가 있나 — 팝오버 CSS 앵커(§8-6)가 돌 브라우저 범위 판단용(코드 사실만)

## 5. allowed_paths — 이 밖은 건드리지 마라

- 리포트 **1개만 생성**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/schedule-research.md`
- 그 외 전부 read-only. CENTURION_DAY 워크트리 · 체크아웃 만들지 마라.

## 6. 진행

1. AGENTS.md → STAFF-SCHEDULE.md · 시안 README → Q1 → Q2 → Q3 → Q4 → Q5
2. 리포트 머리에 **구현 가능성 표**: 기능(조회 보기 · 조회 수정 · 팀 등록/제출 · 총괄 조정/병합/확정 · 출근 인원/언어 셈 · 오른쪽 상세 · 근무 설정 · 같이 볼 팀 · 권한) × 「그대로 됨 / 새로 만들어야 함 / 막힘」 · 한 줄 이유 · 근거. 그다음 질문별 본문 → **정할 것** 목록(STAFF-SCHEDULE §8 항목에 코드 사실을 붙여서)

## 7. 범위 제약 — 하지 말 것

- 설계를 다시 짓지 마라. 테이블 DDL · 마이그레이션 초안 금지 — 스펙 단계.
- 시안을 만들거나 고치지 마라. 로컬 스택 · docker 띄우지 마라. DB 는 **dev 만 · SELECT 만**(접속법은 역할 문서) · prod 금지.
- 키 · 토큰 · 직원 · 환자 실명을 리포트에 적지 마라(수 · 역할명만).

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 문서 URL). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- Q1 은 grep 명령과 히트 수를 리포트에 남겨라(전수였다는 증거).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_8709ef81-d80a-41b8-a960-4891b6563a1f \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
