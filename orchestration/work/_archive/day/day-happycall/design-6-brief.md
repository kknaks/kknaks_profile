# [designer] 해피콜 시안 6판 — 기간 요약 사이드를 예약 현황 사이드 스타일로

너는 **day `designer` 워커**다. **앞 맥락이 없다** — 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall` (코디와 같은 트리 — §5 밖은 건드리지 마라)
**⚠ Claude Design 아님.** 로컬 HTML + JS.

## 1. 먼저 읽을 것

- 5판 브리프 · 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/design-5-brief.md` · `design-5-report.md` — 숫자 · 기간 · 누르면 걸러짐 동작은 **그대로 유지**
- 반려된 모양: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/design/happycall-5-side-rejected.png`
- **기준 모양**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/design/ref-reservation-side.png` + 실물 `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/status/reservation-board/reservations.html` 의 `aside.day-res-side` 마크업 전체

## 2. 사용자 반려 (2026-12-11)

「우리 예약현황 스타일이랑 완전히 다른데?」 — 5판은 `hc-sum__*` 자체 클래스로 표 같은 줄 목록을 그렸다. 예약 현황 사이드는 이렇게 생겼다:
- 맨 위 **헤더 탭 줄** `day-res-side__tabs` > `day-tabs day-tabs--header` > `day-tab`(밑줄 탭)
- 그 아래 **머리 줄** `day-res-notice__head` — 아이콘 + 날짜(`day-res-notice__date` 「2026.12.03 (목)」) + 오른쪽 파란 글자 버튼
- 아래 **회색 바탕 구역** `day-res-req` — 제목 `day-res-req__title`(「예약 요청 **7**」 — 숫자 파랑) + **카드 목록** `day-res-req__list` > `day-rq-card`(테두리 카드 · 왼쪽 동그란 파란 아이콘 · 굵은 첫 줄 · 둘째 줄 · 오른쪽 위 뱃지)

## 3. 이대로 다시 그린다 — 클래스는 예약 현황 것 그대로 · 새 `hc-sum__*` 는 최소

```
[기간 요약]                      ← day-tabs--header 탭 하나(선택됨)
📅 2026.12.11 (금)                ← day-res-notice__head · 기간이면 「2026.12.05 (토) ~ 12.08 (화)」 · 오른쪽 버튼 없음
   전체 8 · 발송 2 · 미발송 6      ← 머리 아래 한 줄(누르면 걸러짐 · 눌린 것 표시) — 발송 비율 막대는 뺀다
─────────── (회색 구역 day-res-req) ───────────
미발송 6                          ← day-res-req__title
 ┌ day-rq-card ─────────────────┐
 │ (아이콘) 다나카 아이   [기한 지남]│  ← 미발송 줄마다 카드 1장: 첫 줄 고객 이름 · 둘째 줄 「12.08 · 기본 해피콜 · 필러 해피콜」 · 뱃지 = 기한 지남이면 빨강 「기한 지남」, 오늘이면 파랑 「오늘」
 │ 12.08 · 기본 해피콜 · 필러 해피콜 │
 └───────────────────────────────┘
 … (기한 지난 것 먼저, 그다음 방문일 순)
```
- 카드를 누르면 → 목록에서 그 줄로 스크롤 + 그 줄 강조(기존 클래스로) — 시안 동작
- 5판의 「해피콜별」 · 「상담실장별」 블록은 **뺀다**(예약 현황 사이드에 같은 모양이 없음). 해피콜 · 상담실장으로 거르기는 왼쪽 필터로 충분
- 뱃지 = 예약 현황 카드 뱃지와 같은 클래스(신규 · 수정 · 취소 뱃지 쓰는 것) 중 색만 맞는 것
- 아이콘 = 예약 현황 카드의 동그란 아이콘 자리 그대로(아이콘 모양은 기존 아이콘 중 전화 · 사람 같은 것이 있으면, 없으면 예약 카드 아이콘 그대로)
- 미발송 0 이면 회색 구역 제목만(「미발송 0」) · 안내 문구 없음

## 4. 확인 (headless · 실제 클릭 · 직렬)

| # | 상태 | 스크린샷 |
|---|---|---|
| Q1 | 처음(오늘) — 사이드 전체 | `design/happycall-6-Q1.png` |
| Q2 | 12.05 ~ 12.08 [검색] — 기한 지남 카드가 위 | `-6-Q2.png` |
| Q3 | 머리 줄 「미발송」 누름 → 목록 · 요약 같이 | `-6-Q3.png` |
| Q4 | 카드 하나 누름 → 목록 그 줄 강조 | `-6-Q4.png` |
| Q5 | 예약 현황 사이드와 **나란히** 비교 이미지(두 사이드 잘라 붙이기) | `-6-Q5-compare.png` |

Q5 를 **직접 열어 보고** 탭 줄 높이 · 머리 줄 · 회색 구역 · 카드 모양이 같아 보이는지 확인한 뒤 보고.

## 5. allowed_paths

- 고침: `reference/2026-12-03-day-design/pages/customer/happycall.html` · `happycall.js` · `happycall.css`
- 스크린샷: `orchestration/work/day-happycall/design/happycall-6-*.png`
- 리포트 1개: `orchestration/work/day-happycall/design-6-report.md`
- 그 밖 금지

## 6. 하지 말 것

- 문구 지어 넣기 금지 — 새 글자(「기간 요약」 탭 · 「오늘」 · 「기한 지남」 뱃지 등은 기존 화면 · 5판에 있음) 외에 새로 쓴 글자는 리포트 「코디 확인」에 전부
- `style=""` 0 · 새로 넣는 JS `.style.` 0 · 새 색 0 · 예약 현황 클래스를 **고치지 마라**(쓰기만)
- 목록 기존 동작 깨지 마라(1판 B1~B4 · 5판 P 동작 중 남는 것)

## 8. 검증

```
Q1~Q5 표 · 사이드 숫자 = 목록 줄 수 · 콘솔 에러 0 · grep style 0 · 쓴 예약 현황 클래스 목록
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_278a1e06-8770-4368-9d62-8e00da47a1df --from term_93fa70d6-eed7-41de-9bdd-02330fb419c0 \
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
