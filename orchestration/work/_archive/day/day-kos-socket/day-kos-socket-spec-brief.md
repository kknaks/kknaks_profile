# [planner] DAY-SPEC — KOS 일정 소켓을 신호로 쓰는 동기화 (이벤트 → 즉시 회차 · 안전망 폴링)

너는 **day `planner` 워커**다. **너는 앞 맥락이 하나도 없다.** 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/roles/day/planner/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/mediness-mediness/day-kos-socket-spec`
base 브랜치: `origin/main`(`45a2e7e3`) → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

## 1. SSOT — 먼저 읽을 것

- **조사 리포트(근거의 SoT)**: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/research-socket-report.md` — DAY 코드 붙일 자리(B6~B12, 파일:줄) · 정할 것 14건
- **소켓 실측(HAR 6개)**: `/Users/kknaks/Library/Application Support/orca/claude-profiles/8654c561-bb3a-4c99-b3d7-e2d0da011a78/home/projects/-Users-kknaks-git-toy-pr2-kknaks-profile/memory/reference_kos_schedule_socket.md`
- **사용자 결정**: `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/_RESUME.md` §2 결정 표 — 특히 「소켓 = 신호」 행
- DAY 코드(읽기 전용): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-kos-socket` (`origin/dev` `d855df18`)
- 기존 문서: `products/day/20-spec.md`(지도) · `20-spec/spec-000-data-model.md`(동기화 §) · `40-architecture/system.md` · `40-architecture/deployment.md`

**여기 없는 건 발명하지 마라.** 결정 안 된 것은 OQ 로 둔다.

**기대는 개념** — 해당 없음.

## 2. 배경

DAY 는 10초마다 병원별로 KOS 오늘 일정 전체를 폴링한다. KOS 웹은 `wss://schedule-socket.kos-solution.com` 으로 일정 변경을 실시간으로 받는다 — 실측으로 예약~귀가 · 메모 6종 · 결제/시술권 · 취소/노쇼 · DAY 쓰기 14종이 1~2초 안에 온다(사진은 안 옴 · 대상 아님). 반영이 늦고(최대 10초+) 조용한 시간에도 10초마다 KOS · DB 를 친다.

## 3. 사용자 결정 (2026-12-08 — 이대로 SPEC 에 쓴다)

1. **소켓은 신호로만 쓴다.** `updated` · `ticketUpdated` 를 받으면 **그 병원의 기존 일정 회차(`sync_schedules_hospital`)를 즉시 1번 발행**한다. payload 를 직접 반영하지 않는다 → 쓰기 큐 확인 · 방 배정 연쇄 · 매출 · 문진 · 화면 신호 · 잠금 · 순서는 **기존 회차가 그대로** 처리한다(조사 정할 것 2 · 3 · 4 · 5 · 6 · 9 · 10 · 14 가 이로써 닫힌다 — SPEC 에 「기존 회차가 처리」로 적는다).
2. **묶기**: 1초 안의 이벤트는 병원별로 1번으로 묶는다. 회차가 도는 중(Redis `schedules` 잠금)에 온 이벤트는 건너뛰지 않고 「한 번 더」 표시 → 회차가 끝나면 바로 1번 더.
3. **안전망 폴링**: 소켓이 그 병원에 붙어 있으면 60초, 끊기면 10초(지금과 같음)로 자동 복귀.
4. **재연결**: 1초 → 최대 30초 지수 백오프 · 매번 `issue-schedule-socket-token` 새로 발급(60초 토큰) · 다시 붙으면 즉시 회차 1번(끊긴 동안 놓친 것 메움).
5. **리스너 프로세스**: 같은 이미지 · 별도 compose 서비스 · 환경(dev · prod · 로컬)마다 정확히 1개 · 병원마다 소켓 1개. 시스템 계정 Bearer 는 기존 공유 토큰(Redis) 재사용 — 로그인 자리 안 늘림.
6. 병원 목록은 `syncable_hospital_ids` 를 60초마다 다시 읽는다. 소켓 주소는 `KosEndpoints` 에 env 칸을 더한다.
7. payload 직접 반영은 **이번 범위 밖**(부하가 남으면 나중) — SPEC 에 「하지 않음」으로 남긴다.

## 4. 무엇을 쓰나

- DAY 문서 관례대로 **새 SPEC 1개**(다음 번호 = `spec-012-…` 로 보임 — 관례 확인)에 위 결정을 규칙(R…)으로 쓴다: 연결 · 토큰 · 이벤트 → 발행 · 묶기/한 번 더 · 안전망 주기 전환 · 재연결 · 병원 목록 · 실패/관측(로그 · 지표 — 연결 상태 · 이벤트 수 · 발행 수 · 끊김) · 환경별 1개 보장 · 하지 않는 것.
- 영향받는 기존 문서를 같이 고친다: `20-spec.md` 지도 한 줄 · `spec-000` 동기화 주기 서술(10초 고정 → 소켓 연결 시 60초) · `40-architecture/system.md` · `deployment.md`(새 서비스 · 메모리 · vm-deploy 확인 목록). 각 문서의 개정 표기 관례를 따른다.
- **열린 것(OQ)**: 조사 정할 것 1(실물 재확인 — 시스템 계정 토큰 발급 · 60초 뒤 연결 유지 · Origin/UA 검사)은 코디가 확인 중이다. 결과가 오기 전이면 OQ 로 두고, 결과는 코디가 따로 알려 준다. 진입점 import 경계(`day.public` vs `python -m`)는 SPEC 이 아니라 WORK 몫이면 그렇게 표시.
- Delivery 표기는 역할 문서 규칙(최초 SPEC = pending baseline)을 따른다.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `products/day/`

## 6. 진행

1. §1 을 읽는다. 2. 관례(번호 · 머리 · 개정 표기 · 규칙 번호)를 기존 spec-010 · 011 에서 확인. 3. 새 SPEC 초안 + 기존 문서 고침. 4. lint. 5. 코디에게 보고 — **WORK(WP) 문서는 이번에 쓰지 않는다**(SPEC 사용자 리뷰 뒤).

## 7. 하지 말 것

- 사용자 결정(§3)을 바꾸거나 대안을 규칙으로 넣지 마라(대안은 「하지 않음」 · 이유 한 줄).
- 화면 문구 · UI 를 지어 넣지 마라(이 작업은 화면 변경 없음).
- 다른 제품 문서 · 커밋 · push 금지.

## 8. 검증

```
python3 scripts/lint-pipeline.py --strict → products/day/ 범위 ERROR 0 (타 제품 기존 WARN/ERROR 는 '무관'으로 분리 보고). 근거 없는 정책 0 · 열린 것은 열린 것으로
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
  --to term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --from term_8261e375-57d2-4a94-8a50-84039464d952 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "planner 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 \
  --text "[worker_done] planner 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_f6208d8f-86b7-4922-b214-ed9b5c55b6a1 --text "[질문] planner: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
