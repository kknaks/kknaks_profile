# [planner] 스케줄 스펙 고침 1 — 검수 WARN 14 반영

**언제**: 해피콜 스펙(spec-014)을 다 쓰고 worker_done 을 보낸 **뒤** 이 지시를 받는다. 해피콜 쪽 변경은 그대로 둔다.

**근거**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-doc-schedule-1-report.md` 「WARN」 W1 ~ W14 — 지적마다 파일:줄 · 고칠 문장 제안이 있다. 아래 코디 기본값이 리포트 제안과 다르면 **아래가 우선**.

| # | 처리 |
|---|---|
| W1 | 리포트 제안 문장 그대로(낡은 줄 셋 취소선 + 개정 ㉕) |
| W2 | OQ-SC-23 을 「12월 변환(dev · prod)」으로 넓힘 · 013 변환 절에 「dev X 예상 = 다섯 팀 밖 직원 행」 한 줄. **기본값 = 스펙 그대로(팀 없는 직원은 확정된 달 원내 현황에서 안 보임)** — 사용자 최종 보고에서 확인받는다 |
| W3 | **데모 근무표(`seed_demo_roster.py`) 은퇴는 하지 않는다** — 로컬 e2e 의 변환 입력으로 남김(넣기 명령 `runtime.staff_roster` 만 은퇴). 013 확인 순서 · 배포 메모에 「prod 변환 실행 = 사용자(결정 [공통])」 한 줄 |
| W4 | 새 행 판정 = 그 회차 insert 된 행(구현 자리 = WORK) · `team IS NULL` 로 판정하지 않음 · 직무 없이 생긴 행은 새 OQ(기본값: 직무가 처음 붙는 회차에 한 번 채움) |
| W5 | 새 OQ · 기본값 = 409 → 다시 읽기(칠한 것 버림) · 안내 글자 비움 |
| W6 | `schedule_draft_cell.merge_version_id`(uuid FK → `schedule_version` · NULL 허용) 칸 추가 · OQ-SC-13 기본값 유지 |
| W7 | OQ-SC-25(근무 설정 들어갈 직원 = 설정 메뉴 권한) · OQ-SC-26(**팀 · 직급 고칠 수 있는 직원 = 설정 메뉴 권한 `may_manage_staff_settings`** — 언어 권한보다 좁게) 으로 올림 |
| W8 | OQ-SC-1 에 「직무 권한 화면 라벨 · 묶음 = 시안 없음 → 비움」 · 「레일 링크 표시 조건 = 화면 열림 조건과 같게(팀 있음 ∨ 총괄 · 대표)」 기본값 · 002 행 끝에 「(OQ-SC-1 이 뒤집히면 이 행 지움)」 |
| W9 | 새 OQ · 기본값 = 결정 단어(팀 · 직급 · 원장 … · 팀원 …) · 빈 값 글자 비움 |
| W10 | Rule 1 뒤 OQ 기본값 = 전체 권한 계정(`DAY_ADMIN_EMAILS`) = 총괄 |
| W11 | spec-011 케이스 두 줄(리포트 제안 그대로) |
| W12 | 013:76 에 「아이콘 = 시안 `schedule.html` 레일 「관리」 svg(icons.html 에 없으면 더함)」 |
| W13 | 「기본 행 목록 상수는 남겨 옮김(8행 · `kind` 포함) — 자리 = WORK」 |
| W14 | `30-work.md:56` 구현 상태 `proposed` |

- OQ-SC-11 에 리포트 §5 권장 한 줄(「이름 고치기가 이번 범위 밖이라 안전 · 고치기가 생기면 다시 정함」).
- 검증: `python3 scripts/lint-pipeline.py --strict` → products/day/ ERROR 0.
- 끝나면 브리프 §9 방식으로 worker_done(subject 「planner 완료: 스케줄 고침 1」).
