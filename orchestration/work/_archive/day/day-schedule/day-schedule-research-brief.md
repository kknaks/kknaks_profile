# [researcher] DAY 직원 스케줄 — 실제 근무표로 「언어별 조절」 · 「일주일 단위 조절」 패턴 읽기 (read-only)

너는 **day `researcher` 워커**다. 먼저 역할 문서를 읽어라(절대경로):
`/Users/kknaks/orca/workspaces/kknaks_profile/day-schedule/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-schedule` (코디 워크트리 · 다른 워커(designer)가 같은 워크트리에서 시안 파일을 고치고 있다 — **그 파일은 건드리지 마라**)

⚠ 너는 맥락이 없다. 이 브리프가 전부다. **read-only 분석** — 코드 · 시안 · 데이터 원본을 고치지 않는다.

## 1. 배경

명동점 직원 스케줄 기능을 설계 중이다. 총괄실장에게 물었더니 이렇게 답했다(원문 요지):

> 모든 팀 오프표는 각 팀장이 팀원과 조율해 1차로 쓰고 총괄에게 알리면 총괄이 검토 후 최종 확정.
> **코디 · 실장팀은 언어별 조절과 일주일 단위 인원조절이 꼭 필요.**
> 원장은 진료일이 정해져 있고 근무일 대체 · 연차만 반영.

사용자가 알고 싶은 것 두 가지:

- **Q1 언어별 조절** — 「외국어(중 · 일 · 영 …) 하나를 할 수 있는 사람이 **실장 + 코디 합쳐 그날 최소 1명**만 있으면 되는 것」인가? 언어마다 최소 인원이 다른가? 실장 / 코디 따로 채워야 하나?
- **Q2 일주일 단위 조절** — 「월~일 한 주 안에서 **사람마다 근무일 수**(예: 주 5일)를 맞추는 것」인가, 「**주차마다 그날그날 인원**(예: 1주차 하루 몇 명)을 맞추는 것」인가, 둘 다인가?

## 2. 데이터 (레포 밖 · 실명 있음)

`/Users/kknaks/.config/day/reference/2026-12-07-staff-schedule/data/`

- `myeongdong-schedule-2026-11.json` · `myeongdong-schedule-2026-12.json` — KOS 공지에서 뽑은 확정 근무표. `roles`(doctor 원장 · counselor 실장 · coordinator 코디 · nurse 간호 · skin 관리) · `days[].date` · `days[].<role>[] = {name, lang?}` (그날 **출근자**). 실장 · 코디만 `lang`(예: `["중"]` · `["중","일"]` · `["한"]` · `[]`). `memo[]` 도 읽어라(반차 · 대체 같은 힌트).
- `myeongdong-notices-2026-11.json` · `-12.json` — 원문 공지(`content`). 파싱 결과가 의심스러우면 원문으로 확인.
- `myeongdong-staff-map-2026-12.json` — 공지 이름 ↔ 계정 매핑(필요하면).
- 필요 없으면 `myeongdong-accounts.json` · `*.real.js` 는 열지 마라.

**쉬는 사람 = 그 직무의 그달 등장 인원 − 그날 출근자.** 같은 사람의 `lang` 이 날마다 다르면 리포트에 적어라.

## 3. 할 것

**Q1 언어**
- 날마다 실장 · 코디 출근자의 언어별 인원(중 · 일 · 영 · 한 · 없음, 여러 언어 = 각각 셈) — 실장만 · 코디만 · 합계 세 가지.
- 언어별 **최솟값 · 최댓값 · 0 인 날 수**(합계 기준 · 실장만 · 코디만). 0 인 날이 있으면 그날 날짜 · 요일 · memo.
- 요일별(월~일) 언어별 평균 — 주말에 더 두는지.
- 사람 수로: 언어별 가능한 사람 수(실장 · 코디 각각).

**Q2 일주일**
- 주 = **월요일 시작 ~ 일요일**. 달 경계에 걸친 주는 11 · 12월을 이어서 센다(11월 첫 주 앞 · 12월 끝 주 뒤는 「부분 주」로 표시).
- (a) **사람별 주당 근무일** 분포(실장 · 코디 · 그리고 비교용으로 간호 · 관리 · 원장) — 온전한 주만으로. 「모두 매주 5일」처럼 고정인지, 들쭉날쭉한지.
- (b) **주차별 하루 인원** — 직무별 주차마다 하루 출근 수 평균 · 최소 · 최대, 요일별 평균.
- 두 해석(a 사람별 주 N일 / b 주차별 인원) 중 데이터가 어느 쪽에 더 맞는지 근거 수치로.
- 2주 단위(격주) 패턴도 보이면 적어라.

**그리고**: 두 질문을 총괄실장에게 확인할 **카톡 질문 초안 2개**(데이터에서 본 수치를 넣어 「이렇게 보이는데 맞나요?」 꼴, 짧게 · 존댓말).

## 4. 산출물 · 위치 (중요 — 프로필 레포는 PUBLIC)

- **실명 들어간 상세**(날짜별 표 · 사람별 표 · 계산 스크립트): **레포 밖** `/Users/kknaks/.config/day/reference/2026-12-07-staff-schedule/analysis/` (새 폴더 · `schedule-pattern.md` + 스크립트 `.py`)
- **레포 안 리포트**: `orchestration/work/day-schedule/research-1-report.md` — **실명 0**(사람은 「실장 A」 「코디 B」 같은 익명 · 숫자만). 구성: ① 결론 한 줄씩(Q1 · Q2) ② 근거 표 ③ 데이터 한계(확정 결과일 뿐 규칙 아님 · 두 달뿐 · lang 파싱 신뢰도) ④ 카톡 질문 초안 2개 ⑤ 스케줄 화면에 넣을 거리 제안(예: 잔디 머리 줄에 날마다 언어별 인원 · 주별 근무일 경고 — **제안만**, 정하지 않음)
- 레포 안에 실명 · 계정 id · 메일 0(grep 으로 확인해 리포트에 적어라). 그 밖의 파일 수정 0.

## 5. 범위 제약

- read-only. 시안(`reference/2026-12-03-day-design/pages/manage/schedule/`) · 브리프 · `_RESUME.md` 건드리지 마라.
- 외부 네트워크 · KOS · DB 접속 금지. 위 파일만.
- 커밋 · push · PR 금지.
- 추측으로 규칙을 「정하지」 마라 — 데이터가 보여 주는 것과 못 보여 주는 것을 나눠 적어라.

## 6. 완료 보고 — 문구 변경 금지

> 핸들은 dispatch preamble 의 값을 믿어라. 아래 코디handle 이 preamble 과 다르면 preamble 쪽으로만.

끝나면 **두 명령 모두** 실행:

```bash
orca orchestration send \
  --to term_bee08548-fcdd-45d7-95cf-353e279a4201 --from <네 워커handle> \
  --type worker_done \
  --task-id <taskId> --dispatch-id <dispatchId> \
  --subject "researcher 완료: 스케줄 언어 · 주 단위 패턴" \
  --body "결론 Q1 · Q2 / 근거 수치 / 산출물 경로 / 실명 grep 결과 / 미결"

orca terminal send --terminal term_bee08548-fcdd-45d7-95cf-353e279a4201 \
  --text "[worker_done] researcher 완료 — 스케줄 언어 · 주 단위 패턴. 상세는 research-1-report.md" --enter
```

막히면: `orca terminal send --terminal term_bee08548-fcdd-45d7-95cf-353e279a4201 --text "[질문] researcher: <질문>" --enter`
