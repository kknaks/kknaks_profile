
# [planner] 예약 현황 · 예약 상세 · 문진 dev 피드백 18건(1 ~ 19 · 12 제외) — SPEC 개정

너는 **day `planner` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec` (base `origin/main` `b24430dd` · 너 혼자 쓴다)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 아래 파일이 전부다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/_RESUME.md` **§2** ← 피드백 표(1 ~ 19 · 12 제외) · 결정 표 · 코디 기본값 행. **계약의 SoT. 다시 열지 마라.** 여기 없는 정책은 발명하지 마라.
- 근거 리포트(같은 폴더): `research-1-report.md`(건별 코드 자리 · 닿는 표면 전수 · 스펙 영향 줄 · §3 「정할 것」 표의 **코디 기본값 열**) · `be-probe-1-report.md`(KOS 데모 실물 — **KOS 경로 · 키 · 동작은 이 리포트 그대로**, 지어내지 마라)
- 「정할 것」 처리: research-1 §3 각 줄 = **_RESUME §2 결정 · 기본값 행이 있으면 그것 → 없으면 research-1 §3 「코디 기본값」 열 → 둘 다 없으면 be-probe-1 「SPEC · 코드에 넣을 때 필요한 것」 후보 중 리포트가 근거를 단 것.** 그래도 비면 OQ 로 열어 둔다(규칙을 짓지 마라). 화면 글자가 시안 · 스펙에 없으면 **비워 두고 OQ**(문구 짓기 금지).
- 기존 SPEC(이 워크트리): `products/day/20-spec/spec-006-reservation-board.md` · `spec-007-reservation-detail.md` · `spec-000-data-model.md` · `spec-003-mobile-app.md` · `spec-008-reservation-request.md` · `spec-002-procedure-board.md`(8 자동 완료 · 17 원장 이름이 닿으면) · `20-spec.md` · `10-decision.md` · `log.md`
- 앞 작업 결정(읽기만): `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/reference/2026-11-24-reservation-detail/reservation-detail-decisions.md`(D 번호) · `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/reference/2026-11-23-reservation/reservation-board-decisions.md`(R 번호) · `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/_archive/day/day-reservations-fix/_RESUME.md`(R41 ~ R48 · OQ-D46 ~ D53)
- 코드(읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2` (`origin/dev` `7ed17b67` · `AGENTS.md` 먼저)

기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

사용자가 11-30 dev 를 실제처럼 써 보고 낸 피드백을 조사 1 · KOS 실물 확인 1 로 닫았다. 이번에 SPEC 을 고치고 → 검수 → WORK · Delivery → 코드까지 간다. 너는 **SPEC 개정**까지.

뒤집는 앞 결정(이력 남기고 뒤집어라): **R41**(1시간 행 → 30분) · R46 · R47 · R48 단위 · **D52**(결과 전 잠김 → 먼저 넘김 · 8) · D41 · B29(바닥 줄 [시술만 진행] → 표 아래 · 14) · OQ-D46 ③(문진 읽기 = 마지막 → DAY 정본 · 19) · `identity_confirmed` 그날 창(7) · 007 L232 「통역필요」 고정(6 — 리포트 6-d).

산출물: 관련 SPEC 개정(006 · 007 · 000 · 003 · 008 · 필요하면 002) · `20-spec.md` · `10-decision.md` · `log.md`. **30-work(WORK) · Delivery 는 이번에 쓰지 않는다** — SPEC 검수 통과 뒤 따로.

## 3. 계약

다른 워커와 합의된 계약 없음(문서 단계). 칸 · 키 이름은 「이름 제안」. 웹 · 앱 JSON 짝이 바뀌는 곳(16 회차 계약 쪼개기 · 15 스냅샷 · 9 이전 방문 칸 · 7 identity)은 앱(spec-003)과 같은 이름으로 적는다.

## 4. 먼저 읽을 핵심 파일

- research-1 §1 요약 표 · §2 건별 「스펙 영향」 줄 번호 · §3 · §5
- be-probe-1 맨 위 표 · 건별 결론 · 「SPEC · 코드에 넣을 때 필요한 것」

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 구현 단계

1. _RESUME §2 피드백 1 ~ 19 를 SPEC 문서별로 묶고 SPEC 문장마다 근거(피드백 # · 결정 행 · 리포트 §)를 단다
2. spec-006: 1(30분 행 · R41 · R45 ~ R48 · 회색 · 높이) · 2(새 예약 미리보기 카드 셈 · 5장 규칙)
3. spec-007: 3 · 4 · 5 · 6 · 7 · 8 · 9 · 11 · 13 · 14 · 15 · 16 · 17 · 18 · 19(웹 화면 · 규칙 · API 표 · 케이스 매트릭스)
4. spec-000: 15 스냅샷 칸 정의(`option_title` = 묶음 이름 · `product_title` 비는 이유) · 7 `identity_check` 판정 · 3 outbox `last_error` 범위 · 19 `questionnaire_history` 정본
5. spec-003: 앱 예약현황 30분(1) · 앱 상세 JSON 짝 변화(7 · 9 · 15 · 16 · 17) · 앱 토스트는 이미 한 장(18 해당 없음 근거)
6. spec-008: /agency 시간 표가 같은 함수로 30분(문장 속 「1시간」 고침)
7. 케이스 매트릭스 · OQ(남은 것만 · 사용자 글자 필요한 것) · `20-spec.md` · `10-decision.md` · `log.md`
8. §8 검증

## 7. 범위 제약 — 하지 말 것

- **12(여권 스캔 국적)는 넣지 마라**(사용자 정책 확인 중).
- 결정 다시 열기 · 화면 문구 짓기 · 공개(open) KOS 경로 새로 두기(DAY 는 내부 API 만) · KOS 경로 · 키 지어내기.
- 커밋 · push · PR · WORK · Delivery.
- 기존 외국인 고객 신분확인 마이그레이션(7)은 범위 밖 — 「나중 마이그레이션」 한 줄만.

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ 범위 ERROR 0 (타 제품 기존 WARN/ERROR 는 '무관'으로 분리 보고). 근거 없는 정책 0 · 열린 것은 열린 것으로
```

- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/planner-1-report.md` — 피드백 # × 고친 SPEC 절 표 · 뒤집은 결정 목록 · 남긴 OQ · lint 결과.
- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_3449d8b5-d098-4bc3-9004-d939faef4448 --from term_84c14d76-a6fe-4493-8ef6-6a927b924e4d \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3449d8b5-d098-4bc3-9004-d939faef4448 \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3449d8b5-d098-4bc3-9004-d939faef4448 --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
