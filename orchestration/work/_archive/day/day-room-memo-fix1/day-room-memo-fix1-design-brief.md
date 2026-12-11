# [designer] 예약 상세 모달 시안 — 예약 정보 2열 · 예약메모 칸 키움 · 건강정보 아래 직원 메모 · 기존 ↔ 바뀐 것 나란히

너는 **day `designer` 워커**다. **너는 앞 맥락이 없다** — 이 브리프와 §1 문서가 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix` (코디네이터 트리 — §5 경로 밖 건드리지 마라)
⚠ **이번 시안은 Claude Design(DesignSync) 이 아니다.** 기준판 정적 HTML 을 복사해 로컬에서 고친다. 역할 문서의 DesignSync 절차는 건너뛴다. (지난 예: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/_archive/day/day-reservations-fix3/design/` 와 그 브리프 `day-reservations-fix3-design-brief.md` — **같은 방식 · 같은 비교 페이지 꼴**로 만든다.)

## 1. SSOT — 먼저 읽을 것

- **결정표**: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/_RESUME.md` §2 (2026-12-10 행 중 「예약 모달」).
- **조사 리포트**: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/research-1-report.md` ② (§2-8 ~ §2-12) — 직원 메모의 실제 기능(목록 · [메모 추가] · 별표(중요) · ⋮ 수정/삭제 · 작성자/수정자 · 날짜 · 본문 100자 · 「중요 수 또는 3개」 + [더 보기]).
- **사용자 스크린샷**: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/shot-reservation-modal.png`(지금 예약 모달 — 예약 상태) · `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/shot-staff-memo.png`(고객 차트의 직원 메모 블록 — 이 모양을 가져온다)
- **기준판(모양 정본)**: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/reference/2026-12-03-day-design/` — `README.md` 먼저 · 예약 상세 `pages/status/reservation-board/res-detail-*.html` · 직원 메모 부품은 `pages/status/procedure-board/board-chart-customer.html` · `pages/customer/chart-*.html` 에서 · 에셋 `assets/`. **이 셸 · 클래스 · 부품만 쓴다.**
- **지금 dev 모달(「기존」의 정본)**: `git -C /Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1 show HEAD:backend/day/templates/partials/reservations_detail.html`(읽기만 · `7d00fdd5`). 기준판과 dev 가 다르면 **「기존」은 dev(스크린샷) 꼴**로 그린다 — 차이는 리포트에.

기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

예약 현황에서 여는 「예약」 모달(왼쪽 고객 · 예약 정보 / 오른쪽 시술 목록 · 수납 정보)을 고친다. 사용자 요청 셋:
1. **예약 정보를 2열로** — 담당자 · 예약 일시 · 동행 · 지정원장 · 유입 경로 · 귀가희망시각 · 통역 · 희망시술(지금 세로 한 줄씩)을 두 칸씩. 그렇게 생긴 자리를 아래 둘에 쓴다.
2. **예약메모 칸을 키운다**(지금 너무 작다).
3. **「건강정보」 아래에 직원 메모 블록** — 고객 차트의 직원 메모(`shot-staff-memo.png`)를 모달 안에서 바로 추가할 수 있게. 메모는 고객 단위 · DAY 저장.

사용자는 **기존과 바뀐 것을 나란히** 보고 판단한다. 시안은 사용자와 같이 몇 번 고친다.

## 3. 계약

해당 없음(시안). 값 뜻은 조사 리포트 ② 그대로.

## 4. 장면 목록 (장면마다 「기존」 | 「바뀐 것」 나란히)

| # | 상태 | 장면 · 보는 것 |
|---|---|---|
| M1 | 예약 · 초진 · 직원 메모 0개 | 기본 꼴 — 2열 예약 정보 · 큰 예약메모 · 빈 직원 메모 블록(빈 상태 글자는 고객 차트에 있는 것 그대로 · 없으면 비움) |
| M2 | 예약 · 재진 · 직원 메모 5개(중요 1) | 「중요 또는 3개」 + [더 보기] |
| M3 | M2 + [메모 추가] 열림 | 입력 칸 · 저장/취소(고객 차트 꼴 그대로) |
| M4 | M2 + 한 메모 ⋮ 메뉴 열림 | 수정 · 삭제 |
| M5 | 예약메모 긴 글(5~6줄) | 키운 예약메모 칸에서 어떻게 보이나 |
| M6 | 귀가 완료 · 문진 제출 · 건강정보 태그 많음(사용자 두 번째 스크린샷 같은 꼴 — 태그 15개) | 태그가 많을 때 직원 메모 블록 위치 |
| M7 | KOS 고객 메모(「특이사항」)가 있는 고객 | **두 안 나란히**: (가) 「특이사항」 줄 그대로 + 직원 메모 블록 따로 / (나) 「특이사항」 줄 없앰 → 직원 메모 블록 안 「기존 고객 메모」(고객 차트 꼴) |

- 모달 전체 크기(1440 화면 기준)는 지금과 같게 — 바뀌면 px 를 리포트에. 앱은 범위 밖.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/design/` — 시안 · 캡처 전부 여기
- 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/design-1-report.md`
- 기준판(`reference/`) · 코드 · 스펙은 **읽기만**.

## 6. 구현 단계

1. 결정표 · 리포트 · 스크린샷 · 기준판 README · 지난 fix3 design 폴더(만드는 방식) 읽기
2. 장면마다 기준판 HTML 을 `design/` 로 복사해 고친다 — 에셋은 복사하지 말고 기준판 `assets/` 를 상대 경로로
3. 비교 페이지 `design/review.html` 한 장: 장면별 「기존 | 바뀐 것」 나란히(fix3 `fix3-review.html` 꼴) · 장면 이름 = §4 번호
4. 헤드리스로 장면마다 1440 캡처 → `design/shots/<번호>-before.png` · `<번호>-after.png`
5. 리포트(장면 표 · 기준판 ↔ dev 차이 · 새 클래스/style grep 결과 · 사용자 확인 거리)

## 7. 범위 제약 — 하지 말 것

- 결정에 없는 칸 · 버튼 · 문구를 넣지 마라(문구는 지금 모달 · 고객 차트에 있는 것만). 꼭 필요한 글자는 비우고 리포트 「사용자 확인」에.
- 장면 안에 새 CSS 클래스 · 손 스타일 금지(2열 배치에 기존 꼴이 없으면 기존 토큰 변수로만 · 그 줄 전부 리포트에).
- 아티팩트 발행 금지(코디가 렌더를 보고 올린다). 커밋 금지. 실명 · 실제 연락처 금지(가짜 값 · 한국어 이름).

## 8. 검증

```
브리프의 화면 · 상태 목록이 시안에 전부 있다(화면별 이름 표) · 로컬 사본이 프로젝트와 같다 · 기준 시안의 테마 · DS 컴포넌트만(x-import 개수 · 손 CSS 0) · 가짜 값만 · 기존 파일 무수정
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
  --to term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --from term_24d07807-d42e-4c9a-8396-243b0456f62d \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "designer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 \
  --text "[worker_done] designer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[질문] designer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
