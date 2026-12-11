# [designer] 해피콜 시안 8판 — 고객 상세를 원내 현황 「상세」 사이드와 **똑같은 스타일**로 (팝업 없앰)

너는 **day `designer` 워커**다. **앞 맥락이 없다** — 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall` (코디와 같은 트리 — §5 밖은 건드리지 마라)
**⚠ Claude Design 아님.** 로컬 HTML + JS.

## 1. 기준 — 이것과 똑같이 보여야 한다

- **실물 스크린샷(dev 원내 현황 · 방 상세)**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/kos-ref/dev-hospital-board-detail.png` — 오른쪽 사이드: 탭 「직원 · 고객 · **상세**」 → 머리 「A-룸4 [사용 중] [닫기]」 → 소제목(카드 밖 · 굵게) 「고객」 「상담」 「시술」 「직원」 → 흰 테두리 카드 안 **왼쪽 회색 라벨 · 오른쪽 값** 줄(`day-res-in-card__kv`) · 시술 줄 = 이름 + 「1/1회」 + 오른쪽 회색 태그 · 빈 칸 = 「—」
- **실제 템플릿(dev `1a3741e8`)**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/code-ref/hospital_board_side.html` · `hospital_board_detail.html` · `hospital_board_ui.html` · `inhouse_card.html` — **이 마크업 · 클래스를 그대로 옮겨 쓴다**(`day-res-side__tabs` · `day-tabs` · `day-tab` · `day-res-req day-hb-detail` · `day-hb-det-title` · `day-hb-det-sub` · `day-res-in-card day-hb-sec` · `day-res-in-card__kv` · `day-hb-kv0` · `day-hb-proc` · `day-hb-pn` · `day-res-dt__tag` · `day-hb-none` 등). 이 클래스들은 이미 `reference/2026-12-03-day-design/assets/dev-62ae72a5/day.css` 에 있다(62곳 확인)
- 대상 화면: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/customer/happycall.html` + `.js` · `.css` · `-data.js`
- 7판 리포트(데이터 · 팝업): `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/design-7-report.md`

## 2. 사용자 반려 (2026-12-11 · 매우 화남)

7판은 고객 상세를 **새 팝업 모양으로 지어냈다.** 사용자: 「원내 현황에서 고객 상세 어떻게 뜨냐 — 스타일이라는 말 몰라?」. DAY 에 이미 있는 **원내 현황 사이드 「상세」 모양 그대로** 써야 한다. 새 모양 · 새 클래스 만들지 마라.

## 3. 이대로

### 동작
- 목록에서 고객 이름 누르면 → **오른쪽 사이드에 탭 「상세」가 생기고 선택**(원내 현황처럼 「기간 요약 · 상세」) · 사이드 내용이 그 고객 상세로 바뀜
- [닫기] 또는 탭 「기간 요약」 누르면 「상세」 탭이 사라지고 기간 요약으로
- 다른 고객 누르면 상세가 그 고객으로
- **7판 팝업(모달) 전부 삭제** — 마크업 · JS · CSS · 이름 링크 `?row=` 꼼수도 원래대로(정적 도우미가 막으면 링크 대신 같은 모양의 버튼/클릭 가로채기 — 리포트에 적기)

### 상세 내용 — 원내 현황 섹션 모양에 값만 바꿔 넣는다
```
다카하시 미오                         [닫기]     ← day-hb-det-title (머리 = 고객 이름 · 배지 없음)
고객                                              ← day-hb-det-sub
┌ inhouse_card 모양: 「다카하시 미오 일본」 + 둘째 줄 영문 ┐
│ 성별 · 나이    여 · 만 32세        │  ← day-res-in-card__kv (라벨 회색 왼쪽 · 값 오른쪽)
│ 차트           12345 · 재진        │
│ 유입           [에이전시] 사쿠라 트래블 │
│ 담당           원장 황윤다 · 실장 한예안 │
연락
┌ 전화 +81 90-… / 보조 +82 10-… / SNS LINE · mio_tkhs / 이메일 … / 언어 일본어 · 통역 일본어 / 수신 동의 마케팅 ✓ · 정보성 ✓ ┐  (줄마다 kv)
직원 메모
┌ 메모 줄마다: 본문 · 아래 작성자 · 시각 · 중요는 ★ — 중요 먼저 → 최신(고객 차트와 같은 순서) ┐
시술 내역
┌ 방문마다 day-hb-proc 줄 모양: 「26.12.05 (토)」 아래 상품 – 옵션 이름 · 오른쪽 태그 = 이번 해피콜 방문이면 「이번 방문」(day-res-dt__tag is-on) ┐
```
- 값 없음 = `day-hb-none` 「—」
- 사이드 높이 전체 사용 · 넘치면 사이드 안 스크롤(원내 현황 상세처럼)
- 7판 데이터(happycall-data.js 의 고객별 가짜 값) 그대로 재사용

## 4. 확인 (headless · 실제 클릭 · 직렬)

| # | 상태 | 스크린샷 |
|---|---|---|
| S1 | 다카하시 미오 상세 — 화면 전체 | `design/happycall-8-S1.png` |
| S2 | 박지우(한국 · SNS 없음 · 메모 0) 상세 | `-8-S2.png` |
| S3 | [닫기] → 기간 요약 복귀 | `-8-S3.png` |
| S4 | **비교**: S1 의 사이드와 `kos-ref/dev-hospital-board-detail.png` 의 사이드를 나란히 붙인 이미지 | `-8-S4-compare.png` |

S4 를 **직접 열어 보고** 탭 · 머리 · 소제목 · 카드 테두리 · 라벨/값 정렬 · 글자 크기가 같아 보이는지 확인. 다르면 고친 뒤 보고.

## 5. allowed_paths

- 고침: `reference/2026-12-03-day-design/pages/customer/happycall.html` · `happycall.js` · `happycall.css` · `happycall-data.js`
- 스크린샷: `orchestration/work/day-happycall/design/happycall-8-*.png`
- 리포트 1개: `orchestration/work/day-happycall/design-8-report.md`
- 그 밖 금지(`assets/` 고치지 마라)

## 6. 하지 말 것

- 새 모양 · 새 클래스 금지 — 원내 현황 클래스로 안 되는 것만 `happycall.css` 에 최소로(리포트에 전부)
- 특이사항 · 주민번호 · 여권번호 없음
- `style=""` 0 · 새 JS `.style.` 0 · 새 색 0
- 목록 · 기간 요약 사이드 기존 동작 깨지 마라

## 8. 검증

```
S1~S4 표 · 쓴 원내 현황 클래스 목록 · happycall.css 에 새로 넣은 규칙 전부 · 콘솔 새 에러 0
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_278a1e06-8770-4368-9d62-8e00da47a1df --from term_ba25913c-4af4-4626-91c2-4d82f3042a8c \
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
