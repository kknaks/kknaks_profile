# [designer] 해피콜 시안 3판 — 관리 › 해피콜/리마인드 · JS 로 실제 동작하는 한 페이지

너는 **day `designer` 워커**다. **앞 맥락이 없다** — 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall` (코디와 같은 트리 — §5 밖은 건드리지 마라)

**⚠ Claude Design 이 아니다.** 로컬 HTML + **JS** 다.

## 1. 먼저 읽을 것

- 2판 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/design-2-report.md`
- 2판 파일(옮길 원본): `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/settings/settings-happycall*.html` · `settings-happycall.css`
- 결정: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/_RESUME.md` §2
- **관리 레일 본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/manage/README.md` · `manage-schedule-s4.html`(레일 「관리」 `aria-current` · 헤더 탭 「직원 스케줄」) · `manage-schedule.js`(시안에 JS 붙이는 방식 · `#장면` 해시)
- **JS 로 동작하는 시안 본**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/customer/happycall.html` + `happycall.js` · `happycall-data.js`(데이터 파일 → 렌더 · 필터가 실제로 동작)

## 2. 왜 다시 하나 — 사용자 지시 (2026-12-11 · 화남)

1. **「JS 로 안 하냐 — 시안을 제대로 확인할 수가 없다.」** 2판은 장면마다 정적 HTML 이라 「선택」 라디오를 눌러도 찾기가 안 나왔다. → **한 페이지에서 실제로 누르며 확인되게** 만든다
2. **자리는 설정이 아니라 「관리」 레일.** 헤더 탭 = 「직원 스케줄」 · **「해피콜/리마인드」**
3. 등록 모달 모양(아래 §3)

## 3. 화면 — 이대로

### 페이지 `pages/manage/manage-happycall.html`
- 셸 = `manage-schedule-s4.html` 셸 그대로(레일 「관리」 `aria-current` · 헤더 탭 「직원 스케줄」(→ `manage-schedule-s4.html`) · 「해피콜/리마인드」(현재)). 에셋 경로는 그 파일과 같게
- 목록(2판 A1 그대로 옮김) + [등록] · 행마다 [수정] · 데이터 파일 `manage-happycall-data.js`(2판 목록 넷 + 리마인드 하나 추가 · 진료항목 12행)
- 목록에 「구분」 칸을 넣는다(값 해피콜 / 리마인드) · 주기 칸은 `방문 후 1일 · 7일` / `방문 3일 전` 꼴 · 이어지는 날짜는 `방문 후 1~7일`
- 0개 상태는 해시 `#empty` 로 확인

### 등록 · 수정 모달 (같은 페이지 안 `<dialog>` · JS 로 열고 닫음)
위에서부터:
```
1줄:  이름* [          ]   구분 [해피콜 ▾]   사용 여부 [●]
2줄:  설명  [                                 ]
3줄:  주기
      방문 후 [ 1 ]일 확인  ×  +         ← 마지막 줄에만 +
      (구분 = 리마인드 → 방문 [ 1 ]일 전 확인)
4줄:  진료항목   ○ 모든 시술  ○ 선택
      (선택이면) [🔍 검색창] / (진료항목)(시술)(기기)(약물) 칩 / n개 선택 · 선택한 것만 [ ] / 결과 표(전체 체크 · 고정 높이 스크롤)
```
- **숫자 칸**: 높이는 DS 기본 36px 유지 · **폭을 두 자리 숫자에 맞게(약 48px) · 가운데 정렬** — 2판 72px 이 글자에 비해 너무 크다는 지적
- 1줄 세 칸은 한 줄(이름이 가장 넓게)
- 모달 폭 720px 유지 · 몸 스크롤

### JS 로 동작해야 하는 것 — 전부
| # | 동작 |
|---|---|
| J1 | [등록] → 빈 모달 · [수정] → 그 행 값이 채워진 모달 · × / 취소 / 바깥 누름 닫기 |
| J2 | 구분 콤보 바꾸면 주기 줄 글자 「방문 후 n일 확인」 ↔ 「방문 n일 전 확인」 |
| J3 | 주기 `+` 줄 추가 · `×` 줄 삭제(줄이 하나면 × 없음) · 숫자만 입력 |
| J4 | 진료항목 라디오: 모든 시술 → 찾기 숨김 · 선택 → 찾기 보임 |
| J5 | 검색창 입력 + 칩(진료항목 · 시술 · 기기 · 약물 — 하나만 눌림)으로 결과 표 걸러짐 · 검색어 비면 전체 12행 |
| J6 | 행 체크 → 개수 갱신 · 머리 전체 체크(보이는 행 기준 · 일부면 indeterminate) |
| J7 | 「선택한 것만」 켜면 고른 행만 · 검색어 · 칩을 바꿔도 고른 것 유지 |
| J8 | 수정 모달은 「선택한 것만」 켠 채 열림(지금 등록된 것이 먼저 보이게) |
| J9 | [저장] → 목록 행이 실제로 추가 · 갱신(페이지 안 메모리 · 새로고침하면 처음으로) · 이름 비면 저장 안 됨(이름 칸 빨간 테두리 `ms-input--error` 류 기존 클래스) · [삭제] → 행 사라짐 |
| J10 | 사용 여부 스위치 → 목록 「사용 / 미사용」 반영 |

## 4. 옮기기 · 지우기

- `pages/settings/settings-happycall*.html` · `settings-happycall.css` **전부 삭제**(관리로 옮김) · `pages/settings/README.md` 의 해피콜 행 삭제
- `pages/manage/README.md` 에 해피콜/리마인드 줄 추가(파일 · `#empty` 해시)
- 고객 › 고객관리 목록(`pages/customer/happycall.*`)은 **건드리지 마라**

## 5. allowed_paths

- 새 파일: `reference/2026-12-03-day-design/pages/manage/manage-happycall.html` · `manage-happycall.js` · `manage-happycall.css` · `manage-happycall-data.js`
- 고침: `reference/2026-12-03-day-design/pages/manage/README.md` · `pages/settings/README.md`
- 삭제: `reference/2026-12-03-day-design/pages/settings/settings-happycall*`
- 스크린샷: `orchestration/work/day-happycall/design/manage-happycall-*.png` (2판 `settings-happycall*.png` 는 지우지 마라)
- 리포트 1개: `orchestration/work/day-happycall/design-3-report.md`
- `assets/` · 다른 화면 금지

## 6. 진행

1. 셸 → 목록 렌더(데이터 파일) → 모달 → J1~J10
2. **J1~J10 을 headless 브라우저로 실제로 눌러 확인**(클릭 · 입력 이벤트 — `el.click()` 만 쓰지 말고 실제 마우스/키 이벤트) — 직렬로 하나씩. 각 동작 뒤 스크린샷 → `design/manage-happycall-J<n>.png`
3. 스크린샷을 **직접 열어 보고** 정렬 · 숫자 칸 크기 · 빈 공간을 고친 뒤 리포트

## 7. 하지 말 것

- 문구 지어 넣기 금지. 화면 글자 = 이 브리프 §3 의 말 + 2판에 있던 글자. 새로 꼭 필요한 글자는 리포트 「코디 확인」에 전부. **모달 제목은 「등록」 · 「수정」 앞에 탭 이름(해피콜/리마인드)을 붙인 꼴**로 두고 코디 확인에 적어라
- `day-seg` 금지 · `style=""` 0(JS 가 넣는 인라인 스타일도 금지 — `hidden` 속성 · 클래스로) · 새 색 0 · 새 CSS 는 `manage-happycall.css` 에만
- 로컬 스택 · docker 금지

## 8. 검증

```
J1~J10 표: 동작 · 확인 방법(이벤트) · 스크린샷 · 통과/실패
```
- `grep -c 'style="'` html 0 · `grep -n "\.style\." manage-happycall.js` 0
- 콘솔 에러 0(headless 로그)

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_278a1e06-8770-4368-9d62-8e00da47a1df --from term_33c6130d-8470-437d-953d-aa93cac956ad \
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
