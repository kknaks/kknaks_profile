# [qa] 로컬 실물 e2e — Delivery #370 스케줄 + 해피콜/리마인드 (Playwright)

너는 **day `qa` 워커**다. 먼저 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/qa/role.md`(+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`). **너는 앞 맥락이 없다.**

대상: **로컬 스택 `http://127.0.0.1:11440`**(코디가 띄움 · 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-happycall-schedule` 미커밋 코드 · KOS DEMO 지점 연결 · worker 동기화 · 소켓 켜짐). **스택 시작 · 멈춤 · 코드 · 문서 수정 금지.** 다른 포트 스택 금지.
- DAY 로그인 = `/Users/kknaks/.config/day/dev-login.local.json` 의 `email` · `password`(값 출력 · 복사 금지 · 스크립트에서 파일을 읽어 써라).
- 로컬 DB(SELECT 만): 포트 11442 · DB `day` · 스키마 `day_dev` · 접속 값은 코드 워크트리 `deploy/local.env` 의 `DATABASE_URL`(출력 금지).
- **KOS 웹**(데모 지점 = dev 와 같은 지점): 로그인은 **테스트 계정** `~/.config/day/kos-test-account.env`(DAY 시스템 계정 쓰지 마라 · 5기기 한도 — 막히면 그 계정 가장 오래된 세션 로그아웃). 끝나면 KOS · DAY 로그아웃.
- 헤드리스 Playwright 1440×900 · ko-KR · 스크립트는 scratchpad.
- **이 로컬 스택은 dev 서버와 같은 KOS DEMO 를 쓴다** — KOS 에 만든 것은 dev 에도 보인다. 만든 것 · 바꾼 것을 전부 리포트에 적고, 끝에 만든 예약은 취소해 둔다(취소도 기록).

## 기준
- 결정표 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/_RESUME.md` §2(취소선 = 취소)
- Delivery `gh issue view 370 -R MediSolveAIDev/CENTURION_DAY` 완료 조건 A4(스케줄) · A5(해피콜)
- SPEC(읽기만): `/Users/kknaks/orca/workspaces/mediness-mediness/day-happycall-schedule-spec/products/day/20-spec/spec-013-staff-schedule.md` · `spec-014-happycall.md`
- **화면 정본 = 시안**(나란히 비교 스크린샷): `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/pages/manage/schedule/schedule.html`(장면 해시) · `work-settings.html` · `pages/manage/manage-happycall.html` · `pages/customer/happycall.html` — 시안 파일을 file:// 로 열어 같은 각도 캡처
- 「직원이 실물에서 만날 자리」: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-code-1-report.md` 끝 절 1~14 · `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/review-code-2-report.md`(있으면)

## 0. 준비(코디가 한 것 확인만)
- 데모 근무표 → 12월 변환은 **코디가** 띄울 때 돌린다(`runtime.schedule_convert --dry-run` 수 → 실행). 그 수가 리포트 머리에 있어야 한다 — 코디 메모 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/qa-prep.md` 를 읽어라.

## 1. 스케줄 시나리오 (각 PASS / FAIL · 스크린샷 · 시안 나란히)
| # | 할 것 | 기대 |
|---|---|---|
| S1 | 레일 「관리」 → 「스케줄 조회」 2026-12 | 12월 확정 v1(변환) 보임 · 잠김 · 출근 인원 · 팀 패널 · 쉬는 날 = 휴무(빈 칸 종일 아님) · 시안 `#V1` 와 나란히 |
| S2 | 조회 [수정] → 칸 3개 칠함 → 빨간 점 → [저장] | 확정 v2 · DB `staff_work_day` 그 칸 바뀜(source schedule) · **원내 현황 출근** 에 반영(휴무로 바꾼 직원이 오늘이면 빠짐) |
| S3 | 등록 2027-01 — 팀장 시나리오: dev 에 팀장이 없으면 **직원 설정에서 테스트용으로 한 직원 직급 = 팀장 지정**(바꾼 것 기록 · 끝에 되돌림) → 그 계정이 없으면 총괄 계정으로 등록 화면 상태만 · 「확인 못 함」 명시 | 작성 중 → [임시저장] → [확정 제출] v1 · 제출 완료 잠김 · [수정] → 빨간 점 |
| S4 | 총괄 등록 — 팀 제출본 → 칠함 → [임시저장] → 팀 재제출 → 병합(파란 점 · 충돌 빨간 테두리) → 충돌 고름 → [확정] | 충돌 남으면 [확정] 꺼짐 · 해소된 충돌 사라짐(W8) · 확정 뒤 조회로 |
| S5 | 근무 설정 — 근무 유형 표(직접 입력 없음 · 8행) · 시각 고침 저장 · 같이 볼 팀 켜고 끔 → 총괄 저장 때 끈 팀 칸 유지 | |
| S6 | 직원 설정 상세 — 팀 · 직급 고르기 · 저장 · 권한 없는 계정은 안 보임 | |
| S7 | 메뉴 — 레일 「관리」 아이콘 · 링크 = 보이는 첫 탭 · 탭 셋(스케줄 조회 · 스케줄 등록 · 해피콜/리마인드) | |

## 2. 해피콜 시나리오
| # | 할 것 | 기대 |
|---|---|---|
| H1 | 관리 › 해피콜/리마인드 — [등록] 모달(이름 · 구분 · 사용 · 설명 · 주기 태그 · 진료항목 검색 다섯 옵션 · 보기 탭 · 전체 체크) · 해피콜 「방문 후 1일」(모든 시술) · 리마인드 「방문 1일 전」(모든 시술) 두 개 저장 · 시안 나란히 | 목록 · 주기 표기 · 저장 막힘(이름 빔 · 주기 0) |
| H2 | 현황판에서 오늘 방문 하나 시술 완료 → [귀가 대기](데모 = 연결 병원) | 6초 안 확인 뒤 고객관리 목록에 **내일 연락 날짜** 줄(기간 고르기) · DB `happycall_line` 1줄 · 다시 [귀가 대기] 류 반복해도 1줄 |
| H3 | [귀가 대기 취소] → 줄 사라짐 → 다시 [귀가 대기] → 새 줄 | |
| H4 | 해피콜에 주기 「7일」 더함 → 무관한 쓰기(메모 저장 등) | 이미 귀가한 방문에 7일 줄 **안 생김**(W2) |
| H5 | **DAY 예약 등록**으로 2일 뒤 예약 만들기(한국어 이름 · 시험 고객) | 리마인드 줄(연락 날짜 = 내일) 생김 · 날짜 변경 → 줄 날짜 다시 계산 · 취소 → 안 보낸 줄 지움 |
| H6 | **KOS 웹(데스크)** 에서 3일 뒤 미래 예약 새로 만들기(기존 고객 1 · **새 고객 1**) | 소켓 → 한 건 다시 읽기 → DAY DB 방문 생김 · 리마인드 줄 생김(새 고객 포함 · W4) — 로컬 worker 로그에서 `saved` / `unknown_visit` 확인(로그 위치는 코디 메모) · 날짜 변경 · 삭제도 |
| H7 | 고객관리 목록 — 칩 · 숨김 · 타입 필터 · 기간 요약(도넛 · 막대 · 미발송 카드) · 발송 체크(누가 · 언제) · 체크 해제 · 상담실장 빈 칸 「없음」 · 시안 나란히 | |
| H8 | 상세 — 고객 이름 눌러 열기 · 원내 현황 상세와 같은 카드 · 동의 뱃지 · ⌘ 클릭(새 탭) = 껍데기 있는 페이지 · 빨리 두 번 = 한 개 | |
| H9 | **전화번호 권한(F1)** — 간호 · 피부관리 직무 계정이 있으면 그 계정으로 상세 → 전화 가려짐. 없으면 「확인 못 함」(직무 바꾸지 마라) | |
| H10 | 해피콜 끄기 → 체크 안 된 오늘 · 앞날 줄 사라짐 · 체크된 줄 남음 | |

## 3. 공통
- 콘솔 오류 · 네트워크 4xx/5xx(의도된 409 제외) 0 · worker 로그에 해피콜 판정 예외 없음 · 원내 현황 · 예약 현황 회귀(열어서 깨짐 없음).

## 하지 말 것
코드 · 문서 · 설정 수정 · 커밋 · 스택 건드리기 · prod · 실 명동점 · 비밀값 · 실명 출력(시험 고객 이름만). **고치지 마라 — 리포트만.**

## 산출물
- 스크린샷: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/qa-shots/`(시나리오 번호 · 시안 나란히는 `-design` 붙임)
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/qa-1-report.md` — 맨 위 판정표(시나리오 × PASS/FAIL/확인 못 함 · 스크린샷 · 비고) · FAIL 재현 절차 + (보이면) 원인 file:line · 만든/바꾼/되돌린 데이터 목록 · 실측 시간(초)

## 8. 검증
```
시나리오별 PASS/FAIL 표 · 브라우저 실물 스크린샷 · FAIL 재현 절차 · 키/토큰/실명 0
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_a65e0c7b-508c-4b7c-bc77-41f59d7647b5 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "qa 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] qa 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] qa: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
