# [designer] 해피콜 시안 4판 — 관리 › 해피콜/리마인드 모달 고치기 (주기 태그 · 검색 기준 없앰 · 스크롤 한 겹)

너는 **day `designer` 워커**다. **앞 맥락이 없다** — 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall` (코디와 같은 트리 — §5 밖은 건드리지 마라)
**⚠ Claude Design 아님.** 로컬 HTML + JS.

## 1. 먼저 읽을 것

- 3판 브리프 · 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/design-3-brief.md` · `design-3-report.md` — J1~J10 동작은 **그대로 유지**
- 3판 파일(고칠 대상): `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/manage/manage-happycall.html` · `.js` · `.css` · `-data.js`

## 2. 사용자 반려 (2026-12-11)

스크린샷(주기 5줄 · 선택 · 검색 상태)을 보고 「딱 봐도 이상하다」:
- 주기 줄이 「방문 후 [ ] 일 확인 ×」로 다섯 번 쌓여 모달 절반을 먹음
- 모달 몸 스크롤 + 진료항목 표 스크롤 = **두 겹** → 위로 밀린 이름 · 구분 줄이 제목 밑에 반쯤 잘려 보임
- 검색 아래 칩(진료항목 · 시술 · 기기 · 약물)이 커다란 회색 버튼 넷처럼 보임 — **그리고 애초에 필요 없다**: 「필러」만 치면 된다

## 3. 고칠 것 — 이대로

### 3-1. 주기 = 입력 하나 + 아래 태그
```
주기   방문 후 [  ]일  [추가]
       [1일 ×] [7일 ×] [14일 ×]
```
- 입력 칸은 **늘 하나**. 숫자 넣고 [추가] → 아래에 태그 · 태그 × 로 삭제 · 숫자 순 정렬 · 같은 날 중복 안 들어감 · 빈칸 · 0 은 추가 안 됨
- 리마인드: `방문 [  ]일 전 [추가]` · 태그 `3일 전`
- 태그 부품 = 기존 DS 에서 고른다(`day-badge` · `ms-badge` 류 — `ms-chip` 36px 알약은 쓰지 마라). 리포트에 쓴 클래스 적기
- 태그가 0개면 저장 안 됨(입력 칸 빨간 테두리 — 3판 오류 표시 방식)
- 「확인」 글자는 뺀다(입력 줄이 문장이 아니게 됨) — 코디 확인에 적어라

### 3-2. 검색 기준 없앰
- 칩 줄(진료항목 · 시술 · 기기 · 약물) **삭제**
- 검색창 하나가 **진료항목명(표기명 · 아래 줄 이름) · 시술 · 기기 · 약물 네 칸을 한 번에** 찾는다(부분 일치 · 대소문자 무시)
- 「필러」 → 12행, 「쥬비덤」 → 약물이 쥬비덤인 행들, 「히알라제」 → 녹이는 주사

### 3-3. 스크롤 한 겹
- **모달 몸은 스크롤하지 않는다.** 이름 · 구분 · 사용 여부 줄은 늘 보인다
- 진료항목 표만 고정 높이 안에서 스크롤 — 모달 전체가 1440×900 화면 안에 들어가게 표 높이를 정하라(「선택」 + 태그 7개 상태 기준)
- 설명 칸은 한 줄 높이로 시작해도 된다(3판 그대로면 그대로)

### 3-4. 목록 · 데이터
- 쥬비덤 이슈 = 태그 7개(1~7일) 그대로 · 목록 표기 `방문 후 1~7일` 그대로

## 4. 확인할 상태 (headless · 실제 클릭/키 이벤트 · 직렬)

| # | 상태 | 스크린샷 |
|---|---|---|
| K1 | [등록] 처음 | `design/manage-happycall-4-K1.png` |
| K2 | 주기 1 · 7 · 3 추가 → 태그 `1일 3일 7일` 정렬 | `-4-K2.png` |
| K3 | 쥬비덤 이슈 [수정] — 태그 7개 · 선택 · 「선택한 것만」 켜짐 | `-4-K3.png` |
| K4 | 등록 · 선택 · 검색 「필러」 · 체크 3 | `-4-K4.png` |
| K5 | 검색 「쥬비덤」 | `-4-K5.png` |
| K6 | 구분 → 리마인드 · `3일 전` 태그 | `-4-K6.png` |
| K7 | 태그 0개 저장 → 오류 표시 | `-4-K7.png` |

모두 **1440×900 한 화면** 캡처(모달이 화면 밖으로 넘치면 실패). 3판 J1~J10 도 다시 돌려 깨진 것 없는지 표로.

## 5. allowed_paths

- 고침: `reference/2026-12-03-day-design/pages/manage/manage-happycall.html` · `.js` · `.css` · `-data.js` · `pages/manage/README.md`(필요하면)
- 스크린샷: `orchestration/work/day-happycall/design/manage-happycall-4-*.png`
- 리포트 1개: `orchestration/work/day-happycall/design-4-report.md`
- 그 밖 금지(고객관리 목록 · assets · 다른 화면)

## 6. 하지 말 것

- 문구 지어 넣기 금지(새로 쓴 글자는 리포트 「코디 확인」에 전부) · `style=""` 0 · JS `.style.` 0 · 새 색 0 · `day-seg` · `ms-chip` 금지
- 스크린샷을 **직접 열어 보고** 「주기 여러 개 · 선택 · 검색」 상태에서 모달이 깔끔한지 확인한 뒤 보고

## 8. 검증

```
K1~K7 표 + J1~J10 재확인 표 · 콘솔 에러 0 · grep style 0
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_278a1e06-8770-4368-9d62-8e00da47a1df --from term_86c517dc-0d01-442e-bdb9-0d8dbf2158b1 \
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
