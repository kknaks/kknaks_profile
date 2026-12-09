# [reviewer_doc] DAY-SPEC-012 KOS 일정 소켓 = 신호 — 문서 검수

너는 **day `reviewer_doc` 워커**다. **너는 앞 맥락이 하나도 없다.** 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/roles/day/reviewer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-kos-socket-spec` (read-only)
base 브랜치: `origin/main`(`45a2e7e3`) — 검수 대상은 `git diff` + 새 파일 `products/day/20-spec/spec-012-kos-schedule-socket.md`

planner 는 작업을 끝내고 대기 중이다 — 파일을 고치지 마라.

## 1. SSOT — 대조 기준

- **사용자 결정(최우선)**: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/_RESUME.md` §2 「소켓 = 신호」 행
- planner 발주서(결정 원문 §3): `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/day-kos-socket-spec-brief.md` + 추가 지시 `planner-instructions-1.md`(실물 A1~A5)
- 조사 근거: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/research-socket-report.md`
- 소켓 실측: `/Users/kknaks/Library/Application Support/orca/claude-profiles/8654c561-bb3a-4c99-b3d7-e2d0da011a78/home/projects/-Users-kknaks-git-toy-pr2-kknaks-profile/memory/reference_kos_schedule_socket.md`
- DAY 코드(사실 확인용 · 읽기만): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket` (`d855df18`)

**기대는 개념** — 해당 없음.

## 2. 배경

DAY 는 10초마다 KOS 오늘 일정 전체를 폴링한다. 사용자는 KOS 일정 소켓을 **신호로만** 써서, 이벤트가 오면 그 병원의 **기존 일정 회차를 즉시 1번 발행**하고 안전망 폴링을 소켓 연결 시 60초 / 끊김 시 10초로 두기로 정했다. planner 가 새 SPEC-012 와 spec-000 · 20-spec · 30-work · system · deployment · log 를 고쳤다.

## 3. 판정할 것

1. **결정 충실도**: _RESUME §2 · 발주서 §3 의 7개 결정이 SPEC 규칙에 빠짐없이 · 바뀌지 않고 들어갔나. 결정에 없는 정책을 새로 만들었나(근거 없는 정책 = FAIL).
2. **사실 정확성**: SPEC 이 인용한 코드 사실(함수 · 잠금 · 경로 · `syncable_hospital_ids` · `KosEndpoints` · compose 서비스 · stg 서버 없음 등)이 DAY 코드(`d855df18`)와 맞나. 실물 사실(토큰 60초 · 만료 뒤 유지 · 44 응답 · Origin/UA 검사 없음 · 이벤트 종류)이 근거 문서와 맞나.
3. **「기존 회차가 처리」 주장**: 정할 것 2·3·4·5·6·9·10·14 를 기존 회차가 정말 처리하나 — 특히 R4 「잠금 중이면 한 번 더」가 Redis `schedules` 잠금 건너뜀(`skipped_locked`)과 맞물리는 방식이 실제 코드로 구현 가능한 서술인가.
4. **OQ 기본값(KS-2 ~ KS-12)**: 각 기본값이 결정과 모순되지 않나. 특히 **KS-8**(`ticketUpdated` 만으로 회차가 시술권 변경을 잡는지) — 기존 회차의 매출/시술권 경로를 코드로 확인해 「잡는다 / 못 잡는다 / 확인 안 됨」을 판정 근거로 적어라. KS-2(묶음 창)도.
5. **기존 문서 정합**: spec-000 개정 ⑬ · 20-spec 지도 · 30-work Spec Coverage(최초 SPEC = spec-baseline:pending 규칙) · system · deployment 가 SPEC-012 와 서로 맞나. 개정 표기 관례를 따랐나.
6. **범위**: 화면 문구 · UI 발명 없음. products/day/ 밖 변경 없음.
7. lint `python3 scripts/lint-pipeline.py --strict` → products/day/ ERROR 0.

## 4. 먼저 읽을 파일

- `products/day/20-spec/spec-012-kos-schedule-socket.md` (새)
- `git -C <워크트리> diff` (6파일)
- DAY 코드: `backend/day/tasks/emr.py` · `backend/day/services/emr_sync.py` · `backend/day/services/emr_sale_sync.py` · `backend/day/emr/kos/client.py` · `backend/day/services/crm_connections.py` · `deploy/compose.yaml`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 리포 파일 수정·생성 금지. 산출물은 브리프가 지정한 리뷰 리포트 파일 1개뿐)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/review-spec-report-1.md`

## 6. 진행

§3 항목마다 PASS/WARN/FAIL + 근거(파일:줄). 종합 판정과 FAIL 이면 고칠 것 목록. 사용자에게 물어야 할 것은 「사용자 확인」 목록으로 따로(최소로).

## 7. 하지 말 것

- 파일 수정 · 커밋 금지. 공유 DB · KOS 호출 금지.
- 결정 자체를 뒤집는 제안은 판정에 넣지 말고 「참고」로만.

## 8. 검증

```
SPEC 을 사용자 결정 · 조사 리포트 · DAY 코드에 대조. lint-pipeline --strict 로 products/day/ ERROR 0. 각 지적에 파일:줄 + 근거. 판정 FAIL/WARN/PASS
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --from term_976acbed-3a3b-4310-8c92-3626c25603cc \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "reviewer_doc 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 \
  --text "[worker_done] reviewer_doc 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[질문] reviewer_doc: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
