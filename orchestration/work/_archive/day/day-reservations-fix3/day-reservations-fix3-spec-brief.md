# [planner] 예약 등록 · 현황판 · 예약 상세 · 통역 언어 — SPEC 개정 1

너는 **day `planner` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec`
base 브랜치: `origin/main` `45a2e7e3` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

너는 앞 맥락이 없다 — 이 브리프와 §1 문서가 전부다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/_RESUME.md` **§2** ← 피드백 표(R1 ~ R3 · B1 · B2 · D1 · D3 ~ D7 · T1 ~ T5 · D2 = 안 함) · 「조사 뒤 최종 판단」 행 · 결정 표. **계약의 SoT. 다시 열지 마라.** 여기 없는 정책은 발명하지 마라.
- `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/research-1-report.md` ← 건별 코드 자리 · 스펙 영향(§11) · **§13 「정할 것」 20건 = 추천값으로 닫힘**(사용자 「응」 12-08 — 단 §13-1 · 13-5 · 13-14 는 _RESUME 「조사 뒤 최종 판단」 행이 우선) · §14 가정 틀린 곳 · §15 확인 안 됨
- **승인된 시안**(사용자 12-08 「이렇게 가자」): `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/design/fix3-review.html` · 캡처 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/design/shots/*-after.png` · 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/design-1-report.md`(「고침 2」 포함). **화면 꼴 · 배치 · 글자는 시안이 정본.** 시안에 없는 글자는 비우고 OQ.
- 기존 SPEC(이 워크트리): `products/day/20-spec/spec-006-reservation-board.md` · `spec-007-reservation-detail.md` · `spec-000-data-model.md` · `spec-003-mobile-app.md` · `spec-008-reservation-request.md` · `20-spec.md` · `10-decision.md` · `log.md`
- 코드(읽기만): `/Users/kknaks/git/CENTURION_DAY` `origin/dev` `ec663a8b`(`git show` 로만 · checkout 금지 · `AGENTS.md` 먼저)
- 앞 작업 결정(읽기만): `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/_archive/day/day-reservations-fix2/_RESUME.md`(#14 · #19) · `…/_archive/day/day-reservations-fix/_RESUME.md`(F4 6개월)

기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

사용자 12-08 dev 실사용 피드백 → 조사 1 → 시안 승인까지 닫혔다. 너는 **SPEC 개정**까지. WORK · Delivery 는 검수 통과 뒤 따로.

핵심:
- **R3 · 귀가희망시각** = KOS `desiredDischargeDateTimeUtc` 로 보냄(기존 `visit.desired_discharge_at` · `writes.py:109 BANNED_TOP` 풀기) · **희망시술** = 예약 단위 DAY 새 칸 · KOS 안 보냄 · R3 값은 KOS 확인 뒤 방문에 붙임(research §13-2)
- **통역(T)** = 새 언어 테이블(공통 · 시드 영어 · 일본어 · 중국어 · 광둥어 · 코드 = 대행사 `interpreter_language` 와 같은 값) + 고객 FK(비면 불필요) · KOS 안 보냄 · **KOS 고객 언어(`customer.language`)와 다른 칸** · 기존 고객 = 빈 값 · 「외국인 = 통역필요」 추정 없앰
- **B1** = **오늘의 지난 시간만** [+] 엶 · 지난 시간 배경 계약을 「닫힘」 회색과 나눔(research §13-13) · 지난 날짜는 그대로 막힘(D46) · KOS 가 몇 시간 전 시각 `reserve` 를 받는지는 근거가 「같은 날 5분 전」뿐 → **OQ + 코드 단계 KOS 데모 실물 확인을 완료 조건에**
- **D5** 고객 정보 수정 = 이름 · 연락처 `profile` 경로 · 생년월일 · 성별 · 국적 `passport` 경로(research §8 · §13-9 ~ 12) · 통역은 DAY 만
- 뒤집는 앞 결정(이력 남기고): 007 「통역필요」 고정 표시 · BANNED_TOP 의 `desiredDischargeDateTimeUtc` · 예약 상태 바닥 [상담사 선택][관리실 선택] · 「제출됨 · HH:MM」 글자 꼴

산출물: 관련 SPEC 개정(006 · 007 · 000 · 003 · 008) · `20-spec.md` · `10-decision.md` · `log.md`. 문서마다 문장에 근거(# · 결정 행 · 리포트 §)를 단다.

## 3. 계약

다른 워커와 합의된 계약 없음(문서 단계). 칸 · 키 이름은 「이름 제안」. 웹 · 앱 JSON 짝이 바뀌는 곳(D4 · D6 · D7 · T3 · B1 past 계약)은 앱(spec-003)과 같은 이름으로 적는다. 앱 화면 꼴 = 웹 시안과 같은 꼴(D4 · D6 앱 포함 — research §13-17).

## 4. 먼저 읽을 핵심 파일

- research-1 §0 · §11 · §13 · §14 · §15
- design-1-report 「사용자 확인」 · 「고침 2」(D 고객 칸 28px 줄 · 예약 메모 안내 「날짜 / 지점 / 특이사항」 · 귀가희망시각 목록 = 예약 시간 규칙)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 구현 단계

1. _RESUME §2 각 번호를 SPEC 문서별로 묶는다(누락 0 — 마지막에 번호 ↔ 문장 대조표를 리포트에)
2. spec-006: R1 · R2 · R3 · B1 · B2(등록 창 · 현황판 · 우클릭)
3. spec-007: D1 · D3 · D4 · D5 · D6 · D7 · T3 · T4(웹 화면 · 규칙 · API 표 · 케이스 매트릭스)
4. spec-000: 언어 테이블 · 고객 FK · 희망시술 칸 · `desired_discharge_at` 쓰기 방향 · KOS 매핑 표(보냄 / 안 보냄)
5. spec-003: 앱 대응(D3 · D4 · D6 · D7 · T3 · B1 계약 · 「지정원장」)
6. spec-008: /agency 「지정 원장」 → 「지정원장」 · 대행사 요청 확정 때 새 칸 · 고객 통역에 복사(§13-4 · 13-8)
7. OQ(남은 것만) · `20-spec.md` · `10-decision.md` · `log.md`
8. §8 검증 · 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/planner-1-report.md`

## 7. 범위 제약 — 하지 말 것

- 결정 다시 열기 · 화면 문구 짓기 · 공개(open) KOS 경로 새로 두기(DAY 는 내부 API 만) · KOS 경로 · 키 지어내기(HAR · 코드 근거만).
- 지난 날짜 예약 열기(이번 범위 밖 — OQ 한 줄).
- 커밋 · push · PR · WORK · Delivery.

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ 범위 ERROR 0 (타 제품 기존 WARN/ERROR 는 '무관'으로 분리 보고). 근거 없는 정책 0 · 열린 것은 열린 것으로 · _RESUME §2 번호 ↔ SPEC 문장 대조표 누락 0
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
