# [planner] 직원 스케줄(관리 › 스케줄 조회 · 등록 · 근무 설정) 스펙

너는 **day `planner` 워커**다. **앞 맥락이 없다** — 아래가 전부다. 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec` (브랜치 `kknaksss/day-happycall-schedule-spec` · base `origin/main` `fa294cd7` → PR 대상 `main` · PR 은 코디가 올린다). 지금은 너 혼자 쓴다. **이번 범위는 직원 스케줄만** — 해피콜/리마인드는 뒤에 같은 브랜치에서 따로 발주한다(건드리지 마라).

## 1. SSOT — 먼저 읽을 것

- **결정 정본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/_RESUME.md` §2 결정 표 중 **[스케줄] · [공통] 행**(사용자 2026-12-11). **취소선 행은 뒤집힌 것.** 여기 없는 정책은 발명하지 마라.
- **화면 · 동작 정본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/STAFF-SCHEDULE.md`(§3 화면 규칙 · §4 상태 · 버전 모델 · §5 셈 규칙은 닫힘) + 시안 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/pages/manage/schedule/`(`schedule.html` 장면 해시 · `schedule.js` · `work-settings.html` · `README.md`). 화면 구조 · 문구는 시안 그대로. **시안에 없는 문구는 짓지 말고 비워 둬라.** STAFF-SCHEDULE §8-9 「지은 문구」는 시안 확정값이다.
- **구현 전 조사**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/schedule-research.md`(CENTURION_DAY dev `e10ee459` · 파일:줄) — §0 판정 표 · Q1(근무표 쓰는 곳 = 넣기 명령 · 읽는 곳 = 원내 현황 `policies/hospital_board.py:262-274`) · Q2 · Q3(직무 · 태그 · `job_role_permission` · `require_permission`) · Q4(근무 유형 9행) · Q5 · 「정할 것」 S1~S19.
- 지금 스펙: `products/day/20-spec/spec-000-data-model.md`(개정 ⑳ `work_shift_type` · `staff_work_day` · 넣기 명령 · `staff` · `job_role` · 권한) · `spec-011-hospital-board.md`(규칙 6 출근) · 설정 화면(`spec-010-room-settings.md` · 직원 설정 · 직무 권한이 있는 스펙을 grep 으로 찾아라).

## 2. 정해진 것 (요약 — `_RESUME.md` §2 원문이 우선)

1. **직원에 DAY 소유 칸 둘 추가**: **팀**(원장 · 실장 · 코디 · 간호 · 관리 — 시안 `roles` · `TEAMS`) · **직급**(팀원 · 부팀장 · 팀장 · 총괄 · 대표). KOS 는 role(`job_role`)만 있고 이름에 팀 · 직급이 섞여 있다(「간호팀장」 · 「총괄실장」 · 「대표원장」). 새 칸은 **KOS 동기화가 덮지 않는다** · 직원 설정에서 DAY 가 고친다 · 처음 값은 KOS role 이름으로 미리 채운다(채우는 규칙 = 스펙). 기존 `job_role` · 직무 권한은 그대로(메뉴 · 버튼 권한).
2. **권한**: 직급 팀장 · 부팀장 = 자기 팀만 편집(등록 · 제출) · 총괄 = 전부 + 조회 [수정] · 확정. 「총괄만」은 권한 키로도 되지만 팀 범위는 팀 · 직급 칸으로 판정.
3. **확정 → `staff_work_day`**: [확정] · 조회 [저장] 때만 쓴다 → **원내 현황 = 확정본만 읽음**. 빈 칸은 **종일 행으로 채워** 쓴다(원내 현황 규칙 손대지 않음). 쉼 유형 ↔ `kind`(day_off · leave · substitute_off)는 **근무 유형에 kind 칸**으로 잇는다. 확정 행 `source` = 새 값 `schedule` · **넣기 명령(`runtime.staff_roster`)은 은퇴**.
4. **버전 · 작업본 · 제출본 · 총괄 초안 · 충돌 · 확정 vN · 같이 볼 팀** = 새 테이블(이번 스펙에서 설계 · STAFF-SCHEDULE §4 모델 그대로 · 「빈 칸도 하나의 값」을 담을 것 · 선례 `reservation_request_version`).
5. **근무 유형 = 근무 설정에 있는 유형만.** 「직접 입력」은 안 쓴다(설정 표 · 물감에 없음). `group` 을 **오전 반차 · 오후 반차로 나눠** 시안 색 둘을 낸다. 시각 · 순서 · 기본값은 근무 설정 화면에서 운영이 채운다.
6. **12월도 띄운다 — 지금 들어가 있는 근무표 = 확정본으로 본다**(사용자 「지금 스케쥴표로 일단 확정」): 배포 때 **변환 스크립트 한 번**으로 기존 `staff_work_day`(출근 행만 · import) → **12월 확정 v1** · 행 없는 칸 = 휴무(대상 = 근무표 다섯 팀 활성 직원) · 「직접 입력」 1칸은 종일로 보이고 시각 스냅샷은 DB 에 남김. 총괄이 조회 [수정] → v2 로 12월 변경분 반영. **prod 는 나중 배포 때 같은 변환**(dev 먼저 · 결과 수 확인) — 변환 절차 · 확인 수를 스펙에 적는다.
7. **마취의사 = 비활성화 예정 → 근무표 대상 아님**(비활성 직원 제외). 언어 셈 원천 = `staff.interpreting_languages`(입력은 운영).
8. **레일 「관리」 신설**(헤더 탭 `스케줄 조회` · `스케줄 등록`) — 해피콜/리마인드가 뒤에 이 레일에 탭을 붙인다. **prod 임시 메뉴 분기(`menu.py` `PROD_HREFS` · `board_only()` · 11-30)도 같이 걷어낸다.** 근무 설정 = 설정 헤더 탭 끝 `근무 설정`(근무 유형 표 · 같이 볼 팀 표).
9. 화면 부품: 팝오버 = 기존 `ui/pop.js placePop` · 상세 = `styles/hospital-board.css` `day-hb-*` 재사용. 프론트는 #369 모듈 구조(`_RESUME.md` [공통]) — WP 에서 쓰므로 스펙엔 한 줄만.
10. 범위 밖(STAFF-SCHEDULE §8-13): 변경 이력 탭 · 확정 뒤 변경 요청 · 최소 인원/필수 언어 경고 · 키보드 · 붙여 넣기 · 엑셀 · 다른 지점 · 예약 등록 「근무표 안내」.

## 3. 계약

- **새 스펙 파일** `products/day/20-spec/spec-013-staff-schedule.md`(번호는 관례 확인 후 다음 번호). spec-000(직원 칸 · 새 표 · 근무 유형 kind/group · `staff_work_day.source` · 넣기 명령 은퇴) · spec-011(출근 = 확정본) · 설정 스펙(근무 설정 탭 · 직원 설정 팀/직급 칸)에 **개정 항목 한 줄씩**(날짜 2026-12-11 · 근거 = `_RESUME.md` §2 · `schedule-research.md`) + 본문 갱신. 옛 문장은 그 스펙 관례(취소선)대로.
- 장면(`#V1` · `#V1-edit` · `#R1` · `#R1-submitted` · `#R1-pending` · `#R2` · 근무 설정)마다 화면 동작 · 막힘 조건(충돌 남으면 [확정] 꺼짐 등)을 시안에서 읽어 규칙으로. 시안과 결정이 다르면 **결정이 우선** + 차이를 보고에 목록으로.
- 테이블은 칸 · 타입 · 제약 · 유일 키까지(spec-000 표 관례). migration 번호는 쓰지 마라(구현 몫).
- WORK: `30-work.md` 관례(Delivery Issue 가 SoT)를 읽고 **실행 단위(WP: 백엔드 · 프론트) 나누기 제안만** 보고에(Issue · work 파일 생성 금지).

## 4. 먼저 읽을 핵심 파일

- 위 §1 순서대로. 코드 근거가 더 필요하면 `git -C /Users/kknaks/git/CENTURION_DAY show e10ee459:<경로>` 로만(checkout · pull 금지).

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 구현 단계

1. 바뀌는 사실이 스펙 어디에 적혀 있는지 **전부 grep** 해서 표(파일 · 규칙 · 줄) — `staff_work_day` · `work_shift_type` · 넣기 명령 · `staff_roster` · 출근 · 근무표 · `job_role` · 직무 권한 · 설정 탭 · 레일 · `menu`. 목록 밖에 낡은 문장이 남지 않게.
2. spec-013 작성 + 닿는 스펙 개정.
3. `python3 scripts/lint-pipeline.py --strict` → products/day/ ERROR 0.

## 7. 범위 제약 — 하지 말 것

- products/day/ 밖 · 코드 레포 수정 금지. 커밋 · push · PR 금지.
- 해피콜/리마인드를 쓰지 마라(레일 「관리」에 뒤에 붙는다는 한 줄만).
- 결정에 없는 빈칸은 OQ(기본값 표시)로 남기고 보고. 직원 · 환자 실명 금지.

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ ERROR 0 (무관한 기존 실패는 분리 보고) · 근거 없는 정책 0 · 지은 화면 문구 0 · 열린 것은 OQ
```

- 보고에: 바뀐 파일 · 개정 목록 · grep 표 · 시안 ↔ 결정 차이 · OQ 목록 · WP 나누기 제안.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_b293b0e0-c661-404f-931d-44022c8df6b9 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
