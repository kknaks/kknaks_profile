# [reviewer_doc] 검수 1 — DAY ↔ KOS 쓰기 원칙 + 펜차트 SPEC(SPEC 1)

너는 **day `reviewer_doc` 워커**다(read-only). 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

검수할 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec` (base `origin/main` `ae8effbc` · planner 미커밋 변경 = `git diff` + 새 파일 `products/day/20-spec/spec-009-pen-chart.md`). **planner 가 같은 워크트리에 있다 — 아무것도 고치지 마라.**

**너는 앞 맥락이 없다.**

## 1. 기준 (SoT)

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/_RESUME.md` **§2 결정 표 전부** — 사용자 12-01 결정(원칙 5줄 · research §9 기본값 · E 펜차트 = 백필 · 예약 취소 · 펜차트 삭제 · 상담 메모 · 공개 API 남김 = 문진 3개 · 고객 방문 이력 · **KOS 없는 DAY 단독 운영 대비**)
- 같은 폴더 `research-1-kos-calls.md`(호출 전수 · §2 원칙 대조 · §3 다시 읽을 API · §4 L-1 ~ L-13 · §5 · §7 · §8) · `planner-1-report.md`(planner 가 어디를 고쳤다고 말하는지)
- KOS 실물 HAR(경로 · 칸만): `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/reference/2026-12-01-pen-chart/`(README · *.har · demo/catalog.json)
- 코드(읽기만 · 「지금 동작」 대조): `/Users/kknaks/git/CENTURION_DAY` `8f13d7ba` — `git -C /Users/kknaks/git/CENTURION_DAY show 8f13d7ba:<path>`
- 데이터 규칙: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/config/projects/day.json` 의 `data_rules`(소프트 딜리트 · 업체 칸 금지 · external_ref)

## 2. 볼 것

1. **빠짐** — 원칙 ① ~ ⑤ 가 research-1 §1 의 쓰기 · 읽기 행(W- · P- · D- · R-*s)과 §4 L-1 ~ L-13 하나하나에 적용됐나(어느 SPEC 의 어느 규칙이 그 행을 덮는지). ext OpenAPI 글(사용자 「Ext 스웨거도 업데이트」) · 공개 API 남김(문진 3개) · 고객 방문 이력 내부 전환 · ext `POST /reservations` 제거(research §7 지워지는 것 전부) · 펜차트(테이블 셋 · ext 흐름 · 삭제 · 백필 · 여러 장 = 한 건 · 파일 이름 32 hex · 저장소 `agreement`)가 다 들어갔나.
2. **발명** — 결정 · 리포트 · HAR 에 없는 정책 · 화면 문구 · KOS 경로 · 칸 · 응답 키. 새 공개(open) KOS 경로.
3. **뒤집기 이력** — SPEC-002 규칙 21 · 개정 ⑭ ⑰ · SPEC-001 `:248` · SPEC-007 D52 · D53 · [다시 시도] · SPEC-008 RQ6 · 006 R58 ~ R61 · 007 고침 6 · 002 규칙 39 · ext 동의서 캐시를 뒤집은 자리에 이력 · 근거가 있나. 문서끼리 옛말이 남아 어긋나지 않나(000 §2.2 정본 ↔ 001 · 002 · 003 · 006 · 007 · 008 · 009 · 40-architecture).
4. **원칙 정합** — 상태 전이(`pending` → `confirmed` / `failed` / `unknown`)가 원칙 ③ ④ 와 맞나(4xx 바로 실패 · 5xx · 시간 초과만 unknown · 재전송 없음 · DAY 값 반영 시점). 「KOS 연결 없는 병원」 갈래가 모든 쓰기에 일관되나(응답 모양 같음 · ext 가 연결 유무를 모름). 직원 토큰 없음 = 바로 실패. 자동 조작 시스템 목록이 research §6 과 같나. 큐 순서 키 · 한 행 여러 호출 · 파일 쓰기가 실제로 구현 가능한 수준으로 정의됐나(코드 `outbox_*` 와 대조).
5. **데이터 규칙** — 새 테이블에 업체 칸 · KOS id 칸이 없나(KOS id 는 `external_ref`) · 소프트 딜리트 · planner 미결 ③(`signed_agreement.status`) 판단.
6. **OQ** — 남긴 OQ(OQ-W-1 ~ 14 · OQ-Q40 ~ 43 · OQ-P1 ~ P10)가 정말 사용자 몫인가 / 기본값으로 닫을 수 있는데 열어 둔 것 / 근거 없이 닫은 것. 분류해라.
7. WORK(30-work) · Delivery 를 쓰지 않았나(Spec Coverage 한 줄은 lint 동기라 허용).

## 3. 검증 · 리포트

```
SPEC·WORK 를 DEC·baseline 에 대조. lint-pipeline --strict 로 products/day/ ERROR 0. 각 지적에 파일:줄 + 근거. 판정 FAIL/WARN/PASS
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/review-doc-1-report.md` — 판정 · 지적 표(심각도 · 파일:줄 · 근거 · 고칠 방향) · OQ 분류 표(사용자 몫 / 기본값으로 닫을 것 / 근거 없이 닫힌 것) · lint 결과.
- allowed_paths: 위 리포트 1개만 생성. 다른 파일 수정 · 생성 금지.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_6213a04f-9d8a-432c-ba62-afbae70755eb --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_6213a04f-9d8a-432c-ba62-afbae70755eb \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_6213a04f-9d8a-432c-ba62-afbae70755eb --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
