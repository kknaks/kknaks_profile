# [designer] 해피콜 시안 2판 — 설정 모달(등록 · 수정)만 다시

너는 **day `designer` 워커**다. **앞 맥락이 없다** — 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall` (코디와 같은 트리 — §5 밖은 건드리지 마라)

**⚠ Claude Design 이 아니다.** 로컬 정적 HTML 이다(1판과 같은 방식). Claude Design 파일을 만들거나 고치지 마라.

## 1. 먼저 읽을 것

- 1판 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/design-1-report.md`
- 1판 모달: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/settings/settings-happycall-add*.html` · `settings-happycall-edit.html` · `settings-happycall.css`
- 결정: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/_RESUME.md` §2
- 부품 본: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/settings/settings-rooms-edit.html`(모달 머리 · 몸 · 발 · `day-res-bk__*` 폼) · `pages/_no-rail/kit/kit-modal.html` · `pages/_no-rail/kit/kit.html`(`ms-radio` · `ms-checkbox` · `ms-chip`)
- KOS 진료항목 화면: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/kos-ref/*.png`

## 2. 왜 다시 하나 — 사용자 반려 (2026-12-11)

1판 등록 모달은 「어떻게 등록하라는 건지 UX 가 하나도 안 보이고 난잡하다」. 원인(코디 진단):
- 모달 폭 880px 고정 → 표 없는 장면은 오른쪽이 텅 빔
- `day-seg`(현황판 보기 전환 부품)를 폼 입력으로 씀 → 아무것도 안 고르면 두 칸 다 회색이라 꺼진 것처럼 보임
- 주기 줄의 세그먼트 · `D+` · 입력 높이가 제각각 · [줄 추가] 가 따로 떠 있음
- 진료항목: 찾은 결과와 고른 것이 한 표에 섞여 무엇이 등록되는지 안 보임

## 3. 사용자 지시 — 이대로

**칸 이름은 메뉴명으로**, 위에서부터:

0. **구분** — `day-combo`, 값은 지금 「해피콜」 하나(나중에 「방문 전 연락」이 붙을 자리 · 지금은 그리지 마라)
1. **이름** (필수)
2. **설명** (새 칸 — 여러 줄 입력 · 선택)
3. **주기** — 줄 여러 개. 한 줄 = `방문 후 [n]일` + 줄 끝 × · 줄 아래 추가 버튼. **「한 번 / 매일」 고르기 없음**(사용자 12-11 — 매일이 필요하면 줄을 여러 개 넣는다). 입력 높이는 `day-res-bk__input` 에 맞춘다
4. **진료항목**
   - 맨 위: 「모든 시술」 / 「선택」 고르기 — `ms-radio` 두 개(세그먼트 금지)
   - 「선택」이면 아래 「찾기」:
     - 1줄: **[검색창]** (넓게)
     - 2줄: **[진료항목 | 시술 | 기기 | 약물]** — 검색할 칸 고르기. `ms-chip` + `aria-pressed` 로 하나만 눌림(진료항목 코드는 뺌)
     - 결과 표: 머리 첫 칸 **전체 선택 체크박스**(`ms-checkbox` · 일부만 체크면 `indeterminate`) · 칸 = 체크 · 표기명/진료항목명(두 줄) · 시술 · 기기 · 약물 · 용량 및 단위
   - **고른 것은 목록으로 늘어놓지 않는다.** 많을 때 좋은 방식으로: 표 위 한 줄에 **선택 개수** + **「선택한 것만」 보기 전환**(누르면 표가 고른 것만 보여 줌 · 거기서 체크를 풀어 뺌). 검색어 · 칩을 바꿔도 고른 것은 유지된다는 전제
   - 표 높이는 모달 안에서 스크롤(고정 높이) — 모달이 화면 밖으로 길어지지 않게

**사용 여부**는 이미 정한 것이라 남긴다 — 이름 줄 오른쪽 스위치로 작게(따로 줄 만들지 마라).

**모달 폭** = 한 값으로 고정(장면마다 폭이 바뀌면 안 됨). 진료항목 표 6칸이 들어가는 최소 폭으로 정하고 리포트에 적어라. 라벨은 왼쪽 위 · 칸 사이 간격 일정.

## 4. 장면 (덮어쓰기)

| # | 파일 | 장면 |
|---|---|---|
| A2 | `settings-happycall-add.html` | 등록 처음 — 구분 해피콜 · 이름 · 설명 빈칸 · 주기 한 줄(방문 후 [ ]일) · 진료항목 아무것도 안 고름 |
| A3 | `settings-happycall-add-search.html` | 등록 — 「선택」 · 칩 「시술」 · 검색 「필러」 · 결과 12행 · 일부 체크(전체 체크 indeterminate) · 선택 개수 |
| A3b | `settings-happycall-add-selected.html` (새) | A3 에서 「선택한 것만」 켠 상태 |
| A4 | `settings-happycall-edit.html` | 수정 — 필러 해피콜(설명 한 줄 채움 · 주기 방문 후 1일 · 방문 후 7일 · 선택 11) · 왼쪽 아래 [삭제] |
| A5 | `settings-happycall-add-all.html` | 등록 — 「모든 시술」(찾기 없음) |
| A1 · A6 | `settings-happycall.html` · `-empty.html` | 목록 — **설명 칸을 넣을지는 건드리지 마라**. 모달만 바꾼다. 단 목록 HTML 안에 모달이 없다면 손대지 않음 |

진료항목 값은 1판과 같다(`kos-ref` 의 12행).

## 5. allowed_paths

- 고침 · 새 파일: `reference/2026-12-03-day-design/pages/settings/settings-happycall.html` · `settings-happycall-*.html` · `settings-happycall.css`
- `reference/2026-12-03-day-design/pages/settings/README.md` (A3b 행 추가)
- 스크린샷: `orchestration/work/day-happycall/design/settings-happycall-*.png` (덮어쓰기)
- 리포트 1개: `orchestration/work/day-happycall/design-2-report.md`
- 고객관리 목록(`pages/customer/happycall.*`) · `assets/` · 다른 화면 금지

## 6. 진행

1. 1판 모달과 `settings-rooms-edit.html` 을 나란히 띄워 부품 · 간격을 맞춘다
2. 장면마다 headless file:// 스크린샷(1440 × 900 · 모달이 길면 1100) — **직렬로 하나씩**
3. 스크린샷을 **직접 열어 보고** 「처음 보는 사람이 위에서 아래로 따라 채울 수 있나」 · 정렬 · 높이 · 빈 공간을 고친 뒤 리포트

## 7. 하지 말 것

- 문구 지어 넣기 금지. 화면 글자 = 이 브리프 §3 의 말(구분 · 해피콜 · 이름 · 설명 · 주기 · 방문 후 · 일 · 진료항목 · 모든 시술 · 선택 · 진료항목 · 시술 · 기기 · 약물 · 표 칸 이름) + 1판에 있던 버튼(취소 · 저장 · 삭제). 그 밖에 꼭 필요한 글자(추가 버튼 · 「선택한 것만」 · 개수 표기 · 검색창 placeholder 등)는 쓰되 리포트 「코디 확인」에 전부 적어라
- `day-seg` 금지 · `style=""` 0 · 새 색 0 · 새 CSS 는 `settings-happycall.css` 에만
- 목록 화면 · 고객관리 화면 건드리지 마라. 단 목록(A1)의 주기 칸 글자가 `D+1 · D+7` · `D+1 ~ D+7 매일` 이면 `방문 후 1일 · 7일` 꼴로만 맞춰라(쥬비덤 이슈 = 방문 후 1 ~ 7일 일곱 줄로 본다 → 목록 표기는 코디 확인)

## 8. 검증

```
장면 표(A2 · A3 · A3b · A4 · A5)마다 파일 · 스크린샷 · 쓴 부품 클래스 · 코디 확인 목록 · 모달 폭 값
```

- `grep -c 'style="'` · `grep -c 'day-seg'` 고친 html 전부 0

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_278a1e06-8770-4368-9d62-8e00da47a1df --from term_ea6642fe-b197-4a29-8929-ed14704ac2c4 \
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
