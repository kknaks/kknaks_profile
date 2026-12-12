# [qa] 로컬 실물 e2e 2 — 사용자 피드백 2(F1~F6) + 오늘 결정 2개 (Playwright)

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

- 추가 기준(이번 범위): 피드백 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/user-feedback-2.md` · 계약 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/contract-fb2.md` · backend 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/be-fix-9-report.md` · frontend 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/fe-fix-4-report.md` · F6 와이어(아티팩트 로컬 사본) `/private/tmp/claude-501/-Users-kknaks-orca-workspaces-kknaks-profile-day--------/f4cf92b3-25ba-437a-bd78-e5897a8992ff/scratchpad/ws-art/work-settings-crud.html`(브라우저로 열어 나란히 비교 — 이것이 F6 화면 정본) · 앞 QA 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/qa-1-report.md`.

## 0. 준비(코디가 한 것)
- 0050 이 바뀌어 로컬 DB 를 0049 로 내렸다 올림 → 데모 근무표 다시 넣음(537) → 12월 변환(A 25 · D 31 · 확정 칸 775 · work 458 / day_off 317 · 확정 v1 하나). 스택 · 리스너 재시작 03:54Z(attached). 앞 QA 때 만든 해피콜 설정 · 줄은 0051 내렸다 올려 **없음**(필요하면 새로 만들고 기록).

## 1. 시나리오 — 기능별 (각 PASS / FAIL · 스크린샷 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/qa-shots/qa2-*.png`)

### 스케줄
| # | 할 것 | 기대 |
|---|---|---|
| F1 | 원내 현황 사이드 「고객 현황」 → 「직원 현황」 · 반복 3회 · 예약 현황 사이드 탭 셋 전환 | 매번 열림 |
| F2 | 원내 현황 「직원 현황」 | 묶음 순서 원장 · 상담실장 · 코디 · 간호 · 관리(빈 팀 안 나옴) · 팀 없는 직원 = 맨 끝 묶음 머리 없음 · 이름 옆 직급 뱃지(DB staff.rank/직무로 맞는지 표본 5명) · 묶음 안 직급→이름 |
| F4 | 탭 글자 | 원내 현황 「직원 현황 \| 고객 현황」 · 예약 현황 「공지 / 예약 \| 고객 현황 \| 직원 현황」 · 예약 현황 직원 현황 = 원내 현황과 같은 내용 · [자리 비움] → [복귀] 한 번(누가 · 언제 기록 · 되돌림) |
| F5 | 근무 설정 `/settings/work` | 시안 work-settings.html 과 나란히: 머리 회색 · 줄 48 · 같이 볼 팀 머리 왼쪽 · 순서 종일 · 오전 반차 · 오후 반차 · 오전 복반 · 오후 복반 · 휴무 · 대체 휴무 · 휴가 |
| F6-R | 근무 설정 평소 | 와이어 R 과 나란히 · 시각 글자 · 입력 상자 없음 · 「구분」 칸 없음 · 뱃지 = shortLabel |
| F6-C | [등록] → 새 행 → 이름 「QA 근무」 · 구분 출근 · 10:00 ~ 19:00 · 문구 「QA」 → [저장] | 201 · 행 남음(새로고침) · 다른 [수정]/[등록] 꺼짐 상태 확인 · 이름 빔 = [저장] 꺼짐 · 같은 이름 「종일」 = 409 토스트 · 구분 휴무로 바꾸면 시각 칸 사라짐 · 시각 고르기 = DAY combobox(30분 24시 · 브라우저 시간 창 안 뜸) |
| F6-U | 「QA 근무」 [수정] → 구분 오후 반차 · 문구 「QA 오후」 → [저장] | 200 · 뱃지 색 · 문구 바뀜 · [취소] 하면 원래대로 |
| F6-D | 「QA 근무」 사용 여부 끔 | 즉시 저장 · 행 흐림 · **스케줄 등록 물감 목록에 안 뜸** · 다시 켜면 뜸 · 끈 상태로 「QA 근무」를 새 칸에 칠하는 요청은 422(가능하면 API 로 확인) |
| T1 | 총괄원장 처음 직급 | 로컬에 직무 「총괄원장」 직원 없음 → DB/시험으로만 · 「확인 못 함(계정 없음)」으로 적어도 됨 |
| S-reg | 스케줄 조회 12월 · 등록(1월) 화면 한 번씩 | 앞 QA 대비 회귀 없음 |

### 해피콜
| # | 할 것 | 기대 |
|---|---|---|
| H-1 | 해피콜 설정 하나 만듦(진료항목 하나 · 방문 후 1일) | 저장 · 「기기」 칸 한 줄 |
| H-2 | 그 진료항목 시술을 `done` 으로 한 방문을 **[귀가 대기]** | **해피콜 줄 안 생김**(DB happycall_line 0) |
| H-3 | 같은 방문을 **귀가(completed)** — 예약 상세 [귀가 처리] 또는 KOS 귀가 | 줄 1개 생김 · 같은 귀가 두 번 들어와도 1개(멱등) |
| H-4 | 귀가 되돌림(가능하면) | 체크 안 된 줄 지움 |
| H-5 | 시술 취소된 방문 귀가(강제 귀가 꼴) | 줄 0 |

### 공통
| # | 할 것 | 기대 |
|---|---|---|
| F3 | 예약 현황 예약 모달에서 상태 바꿈 → 토스트 · 해피콜 설정 모달 · 고객 정보 모달 · 시술실 확인 창 각각 토스트 띄움 | 토스트가 늘 모달 · 어두운 배경 위에 보임 |
| REG | 콘솔 오류 · 4xx/5xx(의도된 것 빼고) · api/worker/scheduler/listener 로그 WARNING/ERROR | 0 |

- 끝에: 만든 근무 유형 「QA 근무」 = 끄고 남겨 둠(삭제 API 없음) · 만든 해피콜 설정 = 끄고 삭제 · KOS 에 만든 예약 취소 · 전부 리포트에 표로.
- 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/qa-2-report.md`(머리 = 결과 표 · FAIL 은 재현 · 원인 짐작 없이 화면 · 로그 그대로). 완료 보고 = §9(subject 「qa 완료: e2e 2」).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_64661e70-595a-4475-a693-8dfd5fc8999a \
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
