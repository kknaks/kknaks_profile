# [designer] 해피콜 시안 — 설정 › 해피콜(목록 · 등록/수정 모달) + 고객관리 목록 업그레이드

너는 **day `designer` 워커**다. **앞 맥락이 없다** — 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall` (코디와 같은 트리 — §5 밖은 건드리지 마라)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

**⚠ 이번 시안은 Claude Design 이 아니다.** 역할 문서의 DesignSync 절차 대신 **로컬 정적 HTML** 로 만든다 — 기존 해피콜 시안과 같은 방식(`reference/2026-12-03-day-design/pages/customer/happycall.*`). Claude Design 파일을 만들거나 고치지 마라.

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/_RESUME.md` §2 결정 표 ← 화면이 따를 결정. **여기 없는 기능은 발명하지 마라.**
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/research.md` — Q4(진료항목 칸) · Q5(목록 칸 원천) · Q6(설정 탭 자리)
- 기존 목록 시안: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/customer/happycall.html` + 같은 폴더 `happycall.js` · `happycall.css` · `happycall-data.js` — 셸 · 에셋(`assets/dev-62ae72a5/`) · 필터 · 달력 · 열 모양의 정본
- 피드백 H1~H4: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/_archive/day/day-chatting/design-feedback.md` 82행~ — **그대로 유지**
- 설정 화면 모달 모양: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/settings/README.md` + `settings-rooms.html` · `settings-rooms-edit.html`(읽기 화면 + `ms-modal` · `day-res-bk__*` 폼 · 삭제는 모달 왼쪽 아래)
- KOS 진료항목 화면: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/kos-ref/*.png` — 진료항목 표 칸(표기명/진료항목명 · 진료항목 코드 · 시술 · 기기 · 약물 · 용량 및 단위) · 검색 콤보 다섯(진료항목명 · 진료항목 코드 · 시술 · 약물 · 기기) · 「시술 = 필러」 결과

**기대는 개념** — 해당 없음.

## 2. 배경 — 무엇을 그리나

DAY 전용 해피콜. 설정에서 「해피콜」을 만들면(이름 · 주기 · 대상 진료항목), 고객이 귀가 대기(시술 끝)로 넘어갈 때 그날 끝난 시술의 진료항목이 걸린 해피콜마다 날짜별 줄이 생기고, 직원은 고객 › 고객관리 목록에서 오늘 연락할 고객을 보고 체크한다.

### A. 설정 › 해피콜 (새 화면)

셸 = `happycall.html` 셸 그대로(같은 `dev-62ae72a5` 에셋) · 레일 「설정」 `aria-current` · **헤더 탭 = dev 코드 그대로 셋 + 넷째 「해피콜」**: 직원 · 직무 권한 · 시술실 관리 · 해피콜(research.md Q6 · `day/menu.py:66-80`). 앞 셋은 링크 없는 탭(`href="#"`)으로 둔다.

| # | 파일 | 장면 |
|---|---|---|
| A1 | `settings-happycall.html` | 해피콜 목록(읽기 화면) — 칸: 이름 · 주기 · 대상 · 사용 여부 · 행마다 [수정] · 목록 위 [등록]. 행 예: 기본 해피콜(D+1 · 모든 시술) · 필러 해피콜(D+1 · D+7 · 선택 진료항목 n개) · 쥬비덤 이슈(D+1 ~ D+7 매일 · 선택 n개) · 꺼진 것 하나 |
| A2 | `settings-happycall-add.html` | [등록] 모달 처음 — 이름 · 주기 · 대상 · 사용 여부 |
| A3 | `settings-happycall-add-search.html` | [등록] 모달 — 대상 「선택한 진료항목」 · 검색 콤보 「시술」 + 「필러」 · 결과 표에 체크 몇 개 |
| A4 | `settings-happycall-edit.html` | [수정] 모달 — 필러 해피콜 값이 채워진 상태 · 왼쪽 아래 [삭제] |
| A5 | `settings-happycall-add-all.html` | [등록] 모달 — 대상 「모든 시술」(진료항목 검색 · 표 없음) |
| A6 | `settings-happycall-empty.html` | 해피콜 0개 |

모달 안 칸:
- **이름**(필수)
- **주기** — 여러 개. 한 줄 = 「한 번 `D+n`」 또는 「매일 `D+a ~ D+b`」. 줄 추가 · 줄 삭제
- **대상** — 「모든 시술」 / 「선택한 진료항목」
- 선택한 진료항목이면: 검색 콤보(진료항목명 · 진료항목 코드 · 시술 · 약물 · 기기 — KOS 순서 그대로) + 입력 → 결과 표(체크 · 표기명/진료항목명 · 진료항목 코드 · 시술 · 기기 · 약물 · 용량 및 단위) · 선택한 수
- **사용 여부**
- 모달 아래: [취소] [저장] (수정 모달은 왼쪽 [삭제] 추가)

### B. 고객 › 고객관리 목록 (기존 `happycall.*` 업그레이드)

바꿀 것만:
- **한 줄 = 고객 · 해피콜 날짜.** 같은 고객 같은 날 해피콜이 여럿이면 한 줄로 묶는다
- **타입 칸 = 걸린 해피콜 이름 칩 여러 개**(예: [기본 해피콜] [필러 해피콜] [쥬비덤 이슈]). 칩에 주기를 붙일지는 「코디 확인」으로 올려라
- **발송 여부 = 줄에 체크 하나**(누르면 그 줄 해피콜 전부 체크)
- **타입 필터 콤보** = 전체 + 설정의 해피콜 이름들
- 시술명 = 그날 끝난 시술의 상품 + 옵션 트리(지금 모양 그대로) · 상담실장 = 상담 기록의 상담사(지금 값 그대로) · 유입 경로 = 방문 유입
- 데이터(`happycall-data.js`)를 위 설정 예시와 맞게 고친다 — 기본만 걸린 고객 · 기본 + 필러 · 기본 + 필러 + 쥬비덤 이슈 · 필러 D+7 만 오늘인 고객 · 발송한 줄 · 지난 줄 섞기
- 나머지(H1~H4 · 방문일 D+n 색 · 달력 · 필터 한 줄 · 「오늘 목록」 기본)는 **그대로**

값: 진료항목 · 상품 · 옵션 이름 = `happycall-data.js` 머리 주석의 명동점 KOS 필러 상품 · `kos-ref/*.png` 에 보이는 진료항목(업무 사전 값 — 공개). 사람 이름은 지금 시안의 가짜 이름만.

## 3. 계약

해당 없음(시안).

## 4. 먼저 볼 파일

- `reference/2026-12-03-day-design/pages/customer/happycall.html:98` — 열 머리
- `reference/2026-12-03-day-design/pages/customer/happycall.js` `render()` · `dayBadge` · `follow()` — 묶음 · 팝오버
- `reference/2026-12-03-day-design/pages/settings/settings-rooms-edit.html:52-61` — 모달 머리 · 몸 · 발

## 5. allowed_paths — 이 밖은 건드리지 마라

- 새 파일: `reference/2026-12-03-day-design/pages/settings/settings-happycall*.html` + 필요하면 `settings-happycall.css` · `settings-happycall.js` · `settings-happycall-data.js`(같은 폴더)
- 고침: `reference/2026-12-03-day-design/pages/customer/happycall.html` · `happycall.js` · `happycall.css` · `happycall-data.js`
- 고침: `reference/2026-12-03-day-design/pages/settings/README.md`(해피콜 행 추가) · `pages/customer/README.md`(해피콜 설명이 있으면 맞춤)
- 스크린샷: `orchestration/work/day-happycall/design/*.png`
- 리포트 1개: `orchestration/work/day-happycall/design-1-report.md`
- `assets/` · 다른 화면 · 코드 레포 금지

## 6. 진행

1. §1 읽기 → A1 셸부터 → A2~A6 → B
2. 장면마다 headless 브라우저로 file:// 스크린샷(1440 폭 · 내용 높이) → `design/` — **직렬로 하나씩**(브라우저 여러 개 동시에 띄우지 마라)
3. 스크린샷을 **네가 직접 열어 보고** 겹침 · 줄바꿈 · 잘림 · 빈 칸을 고친 뒤 리포트

## 7. 범위 제약 — 하지 말 것

- **문구를 지어 넣지 마라.** 화면 글자는 이 브리프 · `_RESUME.md` §2 · 기존 시안에 있는 것만. 빈 상태 안내문 · 도움말 · 설명 문구 금지. 버튼 · 라벨이 꼭 필요한데 근거가 없으면 리포트 「코디 확인」으로
- 클래스는 `medikit.css` · `day.css` · 기존 `happycall.css` 에 있는 것 우선. 새 CSS 는 `settings-happycall.css` · `happycall.css` 에만 · `style=""` 0
- 표 안에 입력 상자 금지(모달 밖 입력 상자 0 — 목록 필터 제외)
- DB 칸 이름을 화면에 그대로 쓰지 마라
- 미결 표시 문제(뱃지 색 · 「발송/미발송」 글자 · 체크 되돌리기 등)는 지금 모양 그대로 두고 새로 정하지 마라

## 8. 검증

```
장면 표(A1~A6 · B 묶음 장면들)마다 파일 · 스크린샷 있음/없음 · 결정과 다르게 그린 곳 · 코디 확인 목록
```

- `grep -c 'style="' ` 새 · 고친 html 전부 0
- 스크린샷 전부 직접 열어 본 뒤 보고

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_278a1e06-8770-4368-9d62-8e00da47a1df --from term_eedd077c-d88c-414e-ba1c-002282dc69cf \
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
