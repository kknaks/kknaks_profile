
# [planner] DAY-SPEC-008 개정 — 외부 에이전시 예약 요청 페이지(계정 · 토큰 · 판정 조회 · 시간 표 · 요청 목록 · 한도) + SPEC-000 · 관련 스펙

너는 **day `planner` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-agency-request-spec`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 아래 파일이 전부다. 이 spec 워크트리는 너 혼자 쓴다.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/reference/2026-11-28-agency-request/agency-request-decisions.md` ← **사용자 결정 AQ1 ~ AQ19. 계약의 SoT. 다시 열지 마라. 여기 없는 정책은 발명하지 마라** — 열린 것은 OQ
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/research-1-report.md` ← 조사(코드 `7af15621` 파일:줄 · 스펙 절 · 「확인 안 됨」 5건). 사실 근거는 여기서 인용
- 확정 시안 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request/design/20261127_에이전시요청_v6.html`(약 4MB · 통째로 Read 하지 말고 `sed -E 's#data:[a-z/+.-]+;base64,[A-Za-z0-9+/=]+#DATA#g'` 로 빼서 grep) · 리포트 `agency-design-2-report.md` ~ `agency-design-6-report.md`(같은 폴더 · 「지은 문구」 표 = 임시 문구 · ⑤ 기본값) · 스크린샷 `design/agency-v6-*.png`
- 링키 안내서 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/reference/2026-11-26-reservation-request/linky-ext-reservation-request-guide.md`(ext 상태 · 오류 · 흐름 — 사람용 요약)

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

SPEC-008(예약 요청 스레드 · stable · #968)은 링키가 ext 키로 예약 요청을 보내는 계약이다. 이번에 **외부 에이전시가 DAY 웹 페이지에서 같은 계약으로** 요청을 보낸다. 새 API 형식을 만들지 않고, 인증만 「ext 키 또는 에이전시 토큰」으로 넓히고(AQ5), 에이전시에게 필요한 읽기 몇 개(판정 조회 · 시간 표 · 요청 목록 · 엑셀)와 로그인만 더한다.

산출물(이 spec 워크트리 `products/day/`):
1. **SPEC-008 개정**(개정 번호 · 이력은 문서 관례) — 꼭 들어갈 것:
   - 에이전시 계정 · 로그인 · 토큰(AQ1 ~ AQ4) — 발급 · 수명 · 로그아웃(폐기) · 실패 한도 · 오류 코드
   - 인증 범위(AQ5) · 에이전시 토큰일 때 E1 ~ E8 의 차이(AQ6 — 스레드 범위 · `funnelId` · `client` · 글쓴이) · **`partner` 의존성을 쓰는 곳 전수**(`git grep -n partner origin/dev -- backend`)
   - 새 경로(이름 제안): 판정 조회(AQ10) · 시간 표(AQ11) · 요청 목록 + 품목(AQ13 ~ AQ15 · AQ17) · 엑셀 · 로그인/로그아웃 — 본문 · 응답 · 오류(기존 `ExtErrorResponse` 모양)
   - 한도(AQ7) — 지금 SPEC-008 의 「분당 60」 줄(조사 Q1 · `spec-008…md` :298 · :328 · :524 근처) 전부
   - 화면(AQ8 · AQ9): 시안 v6 요소 전수 → **넣음 / 뺌 / 바뀜(AQ 번호)** 표 · 시연 막대는 뺌 · 반응형
   - 병원 쪽 「링키」 고정 글자(AQ12 · 조사 요약 7)
   - 케이스 매트릭스 · 시안과 다른 곳 · OQ
2. **SPEC-000 개정**: 에이전시 표 · 토큰 표 · 스레드의 에이전시 FK(이름 제안 · 기존 표 관례)
3. 그 밖에 닿는 스펙(로그인 SPEC-001 · 예약 현황 SPEC-006 R49 「수납」과 다른 지표라는 줄 · 예약 유입 채널 필수(AQ13) 관련 SPEC-007 등)은 **근거와 함께 필요한 만큼만** — 고친 이유를 log 에
4. `20-spec.md`(Scope · SPEC Bundle) · `10-decision.md`(AQ 를 결정으로 — 기존 관례) · `log.md`. **30-work(WORK)는 쓰지 않는다** — SPEC 검수 통과 뒤 따로

## 3. 계약

다른 워커와 합의된 계약 없음(문서 단계). 경로 · 칸 · 표 이름은 「이름 제안」. 기존 ext 계약(E1 ~ E8 본문 · 상태 · 오류)은 **바꾸지 않는다**(인증 · 한도 · 에이전시 범위만).

## 4. 먼저 읽을 핵심 파일

문서(이 워크트리): `products/day/20-spec/spec-008-reservation-request.md` · `spec-000-data-model.md` · `spec-001-login-session.md` · `spec-006-reservation-board.md`(R49) · `spec-007-reservation-detail.md`(유입 채널) · `20-spec.md` · `10-decision.md` · `log.md`

코드(read-only · `git -C /Users/kknaks/git/CENTURION_DAY show origin/dev:<path>` · **fetch 하지 마라** — 조사 기준 `7af15621` 이 지금 `origin/dev`): 조사 리포트가 짚은 파일:줄(ext.py · ext_reservation_requests.py · reservation_request_ext*.py · reservation_request_reads.py `read_day` · policies/reservation_request.py · models/purchase.py · queries/customer_sales.py · login · session · models/staff.py · models/reservation_request.py · funnel 모델)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 구현 단계

1. AQ1 ~ AQ19 를 화면 · 동작 · API · 데이터별로 묶는다. SPEC 문장마다 AQ 번호(또는 기존 RQ)
2. 시안 v6 요소 · 문구 전수 → 넣음 / 뺌 / 바뀜 표(지은 문구는 「임시(기획 확인)」)
3. API 표 · 데이터 표 · 인증 · 한도 표 · 케이스 매트릭스(결정 · 시안 · 조사에 없는 경우는 OQ)
4. SPEC-000 · 닿는 스펙 개정
5. `20-spec.md` · `10-decision.md` · `log.md`
6. §8 검증

## 7. 범위 제약 — 하지 말 것

- **화면 문구를 지어 넣지 않는다.** 시안에 있는 것만 · 결정 때문에 새로 필요한 문구는 비우고 OQ
- AQ 를 다시 열지 않는다. 어긋나 보이면 OQ + 코디에게 질문(아래 명령)
- 금액(AQ15): 할인 · 환불 줄 · 결제 수단 · 실입금 셈을 넣지 마라. 시안 v3 ~ v5 의 금액 표시는 버려졌다(v6 가 정본)
- 범위 밖: 에이전시 계정 관리 화면 · 여러 병원 · 통계 · 정산 수수료 · 방문 뒤 환불 동기화(AQ16) · 링키 안내서 내용 변경(한도 빼고 · AQ19 — 안내서는 profile 레포라 너는 손대지 않음, 고칠 줄만 보고에)
- 기획안 · 다른 제품 폴더를 고치지 않는다 · 실제 고객 · 에이전시 이름 · 비밀값을 쓰지 않는다

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ 범위 ERROR 0 (타 제품 기존 WARN/ERROR 는 '무관'으로 분리 보고). 근거 없는 정책 0 · 열린 것은 열린 것으로
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 보고 본문에 AQ1 ~ AQ19 중 SPEC 에 반영 안 된 번호(있으면 이유)와 OQ 목록을 적어라.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --from term_5e4e8da8-55be-4896-8105-0d0ca4435a78 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: SPEC-008 개정(에이전시)" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] planner 완료 — SPEC-008 개정(에이전시). 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
