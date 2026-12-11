# [designer] 해피콜 시안 5판 — 고객관리 목록 오른쪽 「기간 요약」 사이드 (JS 동작)

너는 **day `designer` 워커**다. **앞 맥락이 없다** — 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall` (코디와 같은 트리 — §5 밖은 건드리지 마라)
**⚠ Claude Design 아님.** 로컬 HTML + JS.

## 1. 먼저 읽을 것

- 대상 화면: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/customer/happycall.html` + `happycall.js` · `happycall.css` · `happycall-data.js` — 목록 · 필터(타입 · 방문일 기간 · 시술명 · 상담실장 · 발송 여부) · 「오늘 목록」 기본 · 방문일 D+n 색(전 회색 · 당일 파랑 · 지남 빨강)이 이미 JS 로 동작한다
- 1판 리포트(이 화면 규칙): `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/design-1-report.md`
- 사이드 부품 본: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/status/reservation-board/reservations.html` 의 `aside.day-res-side`(공지 / 예약 사이드 — 머리 · 칸 모양)

## 2. 배경

코디가 방금 `happycall.html` 에 빈 사이드(`<div class="day-content">` + `<aside class="day-res-side" aria-hidden="true">` · 280px)를 넣었다. 사용자: 「여기에 기간 요약 정보」 → 아래로 정했다.

## 3. 만들 것 — 이대로

### 기간
- **기본 = 오늘**(목록의 「오늘 목록」과 같은 줄들) · 필터에서 **방문일 기간을 고르고 [검색]** 하면 그 기간 · [지우기] 하면 오늘로
- 사이드 머리에 지금 기간 표시: 오늘이면 「오늘」, 기간이면 `12.05 ~ 12.08`
- 요약은 **목록이 보여 주는 줄과 같은 범위**를 센다(타입 · 시술명 · 상담실장 · 발송 여부 필터도 그대로 적용된 뒤의 줄). 줄 = 목록 한 줄(고객 · 날짜)

### 항목 (위에서부터)
```
기간 요약                 오늘
───────────────────────────
전체        24
발송        15   ████░░  62%
미발송       9
 └ 기한 지남  3            ← 목록 D+n 빨강과 같은 기준
───────────────────────────
해피콜별 (전체 / 발송)
 기본 해피콜   10 / 7
 필러 해피콜    8 / 5
 쥬비덤 이슈    6 / 3
───────────────────────────
상담실장별 미발송
 한예안 4 · 변은수 3 · 황연진 2   (0 은 안 보임 · 많은 순)
```
- 해피콜별: 한 줄에 칩이 여럿이면 칩마다 센다
- 막대는 기존 DS 에 비율 막대가 있으면 그것, 없으면 `happycall.css` 에 기존 토큰 색으로 단순 막대
- 「구분별(해피콜 / 리마인드)」은 이 목록 데이터에 리마인드 줄이 아직 없으므로 **넣지 않는다**

### 누르면 걸러짐
- 「발송」 · 「미발송」 → 필터 발송 여부를 그 값으로 바꾸고 목록 갱신
- 「기한 지남」 → 미발송 + 기한 지난 줄만
- 해피콜 이름 → 필터 타입을 그 이름으로
- 상담실장 이름 → 필터 상담실장을 그 사람으로
- 다시 누르면 풀림(또는 [지우기]) · 눌린 항목은 표시(기존 선택 표시 클래스)

## 4. 확인 (headless · 실제 클릭 · 직렬)

| # | 상태 | 스크린샷 |
|---|---|---|
| P1 | 처음(오늘) | `design/happycall-5-P1.png` |
| P2 | 방문일 12.05 ~ 12.08 [검색] | `-5-P2.png` |
| P3 | P2 에서 「미발송」 누름 → 목록 · 요약 같이 | `-5-P3.png` |
| P4 | 「기한 지남」 누름 | `-5-P4.png` |
| P5 | 해피콜 「필러 해피콜」 누름 | `-5-P5.png` |
| P6 | [지우기] → 오늘로 | `-5-P6.png` |

요약 숫자와 목록 줄 수가 맞는지 JS 로 세어 리포트 표에 적어라.

## 5. allowed_paths

- 고침: `reference/2026-12-03-day-design/pages/customer/happycall.html` · `happycall.js` · `happycall.css` · `happycall-data.js`(필요할 때만 — 기한 지남 · 상담실장 분포가 보이게 줄 몇 개 보탤 수 있음)
- 스크린샷: `orchestration/work/day-happycall/design/happycall-5-*.png`
- 리포트 1개: `orchestration/work/day-happycall/design-5-report.md`
- 그 밖 금지(관리 › 해피콜/리마인드 화면 · assets · 다른 화면)

## 6. 하지 말 것

- 문구 지어 넣기 금지 — 화면 글자 = §3 그림의 글자 + 기존 화면 글자. 새로 꼭 필요한 글자는 리포트 「코디 확인」에 전부
- `style=""` 0 · JS `.style.` 0(막대 폭은 CSS 변수 대신 `<meter>`/`<progress>` 또는 클래스 단계로 — 인라인 스타일 금지) · 새 색 0
- 목록 기존 동작(H1~H4 · 달력 · 필터 · 발송 체크) 깨지 마라 — 1판 B1~B4 다시 확인

## 8. 검증

```
P1~P6 표(요약 숫자 · 목록 줄 수 일치) · 1판 B1~B4 재확인 · 콘솔 에러 0 · grep style 0
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_278a1e06-8770-4368-9d62-8e00da47a1df --from term_cbe73ff3-d282-4328-953c-cf72df6b8acb \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "designer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_278a1e06-8770-4368-9d62-8e00da47a1df \
  --text "[worker_done] designer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_278a1e06-8770-4368-9d62-8e00da47a1df --text "[질문] designer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
