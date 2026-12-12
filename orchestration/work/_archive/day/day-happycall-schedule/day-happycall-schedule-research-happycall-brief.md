# [researcher] 해피콜/리마인드 — 구현 가능성 조사 (dev 최신 위)

너는 **day `researcher` 워커**다. **앞 맥락이 없다** — 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜` (코디와 같은 트리 — **다른 researcher 워커(직원 스케줄)도 같은 트리에서 조사 중**. 리포트 파일 1개 외에는 아무것도 만들거나 고치지 마라)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

**코드 기준 = CENTURION_DAY `origin/dev` `e10ee459`** (12-11 #369 프론트 리팩터 머지 — 웹 JS 가 ES 모듈 + Rollup 생성물로 바뀌었다). canonical `/Users/kknaks/git/CENTURION_DAY` 는 사용자 체크아웃이다 — **checkout · pull 금지.** `git -C /Users/kknaks/git/CENTURION_DAY show e10ee459:<경로>` · `git grep <패턴> e10ee459 -- <경로>` 로만 읽는다. 루트 `AGENTS.md` 를 먼저 읽어라.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/HAPPYCALL.md` ← **정본 · 구현 인계.** §2 정해진 것은 닫혔다 — 바꾸자고 제안하지 마라. 설계에 문제가 보이면 「정할 것」에 적는다.
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-happycall/research.md` ← **앞 조사(코드 `1a3741e8` 기준).** 이번 조사는 이걸 처음부터 다시 하는 게 아니다 — dev 최신에서도 맞는지 확인하고, 빈 곳을 채운다.
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-happycall/_RESUME.md` §2 — 결정 근거
- 시안: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/reference/2026-12-03-day-design/pages/manage/manage-happycall.html` · `pages/customer/happycall.html` (+ 같은 폴더 js) · 상세 사이드 사본 `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/_archive/day/day-happycall/code-ref/`
- KOS HAR 모음(KOS 경로 근거가 필요할 때): `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/INDEX.md` 「KOS 경로 → HAR」

**기대는 개념**
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/para/areas/concept/db/foreign-key.md` — 해피콜 줄이 무엇을 FK 로 가리킬지 볼 때.

## 2. 배경

해피콜/리마인드 시안이 닫혔다(HAPPYCALL.md). 이제 스펙 → WP → 구현으로 간다. 그 전에 **「지금 dev 코드 위에서 이 설계가 구현 가능한가」**를 확정한다. 결과는 기능 단위 **「그대로 됨 / 새로 만들어야 함 / 막힘」** 표다. HAPPYCALL.md §4 남은 결정을 사용자가 고를 수 있게 코드 사실을 모은다(결정은 하지 않는다).

## 3. 계약

해당 없음(조사).

## 4. 질문 — 답할 것 (우선순위 순)

**Q1. 앞 조사 재확인** — research.md 결론 표(Q1~Q7)의 `파일:줄` 근거가 `e10ee459` 에서도 그대로인가. `git diff 1a3741e8 e10ee459 -- backend/` 로 바뀐 파일을 보고, 바뀐 것만 새 줄 번호 · 새 결론으로. alembic head 가 지금 무엇인가.

**Q2. 리마인드 생성 시점의 입구 전수 (HAPPYCALL §4-1)** — 리마인드 = 「방문 n일 전」. 예약이 **생기고 · 날짜가 바뀌고 · 취소되고 · 노쇼 되는** 코드 경로를 **전부 grep 으로 센다**(목록을 주지 않는다). DAY 예약 등록 · 예약 변경 · KOS 소켓/폴링 동기화(`apply_schedules` 등) · ext(에이전시 요청 · 차티) · 앱 · 백필.
- 경로마다: 파일:줄 · 트랜잭션 경계 · 같은 예약이 두 번 들어올 수 있나
- 예약 전에 `visit` 행이 이미 있나(예약 = 방문 행인가) · 리마인드 줄이 가리킬 대상 후보 · 진료항목을 예약 시점에 알 수 있나(예약에 시술 · 진료항목이 붙나 — 그래야 「선택 진료항목」 리마인드가 걸린다)
- 결론: 리마인드를 「예약 잡힐 때 미리」 만들 때 / 「매일 조회로 계산」 할 때 각각 무엇이 필요한가(코드 사실만)

**Q3. 「발송」의 실제 경로 (HAPPYCALL §4-3)** — 지금 DAY 에 고객에게 **문자 · 알림톡 · LINE · 이메일** 을 보내는 코드가 있나(grep 전수 · 앱 푸시는 직원용이니 구분). KOS 내부 API 에 메시지 발송 경로가 있나(HAR INDEX 에서). 있으면 경로 · 쓰는 곳, 없으면 「없음」.

**Q4. 화면 자리 · 부품 (리팩터 뒤)**
- 관리 레일 › 헤더 탭(「직원 스케줄」 옆)이 dev 에 있나 · 없으면 레일 · 탭 정의 위치(`menu.py`) · 고객 레일 › 「고객관리」 탭 자리
- 목록 · 사이드가 재사용할 부품이 #369 뒤 어디 있나: 예약 현황 사이드 틀 · 원내 현황 사이드 「상세」(`hospital_board_side/detail.html`) 템플릿 · 그 JS 모듈 · CSS 파일. 새 화면 JS 를 넣는 규칙(ES 모듈 원본 · Rollup 생성물 · 레포 문서 근거)
- 진료항목 검색 콤보로 쓸 수 있는 기존 부품이 있나

**Q5. 매일 도는 일** — research Q7 이후 바뀐 게 있나(시각 기반 작업). 「기한 지남」 · 「오늘 목록」 은 조회 시 계산으로 되는지만.

## 5. allowed_paths — 이 밖은 건드리지 마라

- 리포트 **1개만 생성**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-스케쥴-해피콜/orchestration/work/day-happycall-schedule/happycall-research.md`
- 그 외 전부 read-only. CENTURION_DAY 워크트리 · 체크아웃 만들지 마라.

## 6. 진행

1. AGENTS.md → research.md · HAPPYCALL.md → Q1 → Q2 → Q3 → Q4 → Q5
2. 리포트 머리에 **구현 가능성 표**: 기능(설정 화면 · 해피콜 생성 · 리마인드 생성 · 목록 · 사이드 상세 · 발송) × 「그대로 됨 / 새로 만들어야 함 / 막힘」 · 한 줄 이유 · 근거. 그다음 질문별 본문 → **정할 것** 목록(HAPPYCALL §4 항목에 코드 사실을 붙여서)

## 7. 범위 제약 — 하지 말 것

- 설계를 다시 짓지 마라. 테이블 DDL · 마이그레이션 초안 금지 — 스펙 단계.
- 시안을 만들거나 고치지 마라. 로컬 스택 · docker 띄우지 마라. DB 를 볼 일이 있으면 **dev 만 · SELECT 만**(접속법은 역할 문서) · prod 금지.
- 키 · 토큰 · 환자 실명을 리포트에 적지 마라.

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 문서 URL). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- Q2 · Q3 는 grep 명령과 히트 수를 리포트에 남겨라(전수였다는 증거).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47e68e3d-361b-4406-a64d-caaec7784a9c --from term_1402d71c-62e8-43d5-92d2-599930135bce \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47e68e3d-361b-4406-a64d-caaec7784a9c --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
