# [designer] 에이전시 요청 페이지 시안 v5 — 요청 목록 표 다듬기

너는 **day `designer` 워커**다. 이 지시서와 아래 「읽을 것」이 전부다.

- 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/designer/`
- 작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청` (코디 워크트리 · 혼자 탐)
- ⚠ DesignSync 안 씀. 로컬 HTML 한 파일.

## 1. 읽을 것

`W=/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request`

- `$W/day-agency-request-design-brief.md` — v2 브리프(범위 제약 · 검증 규칙 그대로 유효)
- `$W/design-4-instructions.md` · `$W/agency-design-4-report.md` — v4 지시 · 결과
- `$W/design/20261127_에이전시요청_v4.html` — **v5 의 출발 파일**(grep · 줄 범위로)
- `$W/design-v2-feedback.md` — 피드백 표(10 ~ 12 가 이번 것)
- 기준 시안 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/_archive/day/day-reservation3/design/20261126_예약현황_시연_v15.html` — `f-combo`(:1154 ~ :1170 · 마크업 :2199 근처) · `.md` 모달 부품

## 2. 바꿀 것 — 탭 「요청 목록」만

| # | 자리 | 바꿀 것 |
|---|---|---|
| 10 | 표 「실결제」 열 | 그 오른쪽에 **접기 · 펴기 열**(아이콘 단추) — 품목 줄이 있는 요청만 단추가 있고 누르면 그 줄의 품목 줄을 접고 편다. 기본 = 접힘 또는 펼침 중 네가 정하고 리포트에. 머리 칸에 「모두 접기 · 펴기」가 필요한지는 ⑤ 질문 |
| 11 | 줄 누름 → 상세 | 오른쪽 서랍을 **모달로**(기준 `.md` 창 · 가운데 · 안쪽 = 지금 서랍 내용: 요약 + 스레드 두 칸 · 닫기). 요청 현황 탭의 3칸 상세는 **그대로 둔다**(사용자 「현황은 괜찮아」) |
| 12 | 상태 필터 | 검정 `.chip.is-on`(예약 현황 「하나 고르기」 탭 부품)을 쓰지 마라 — 여러 개 고르는 필터에 맞지 않다. 기준 `f-combo` 드롭다운 + **다중 선택**(열면 상태 4개 체크) + 고른 값은 상자 안 **칩(× 로 빼기)** — 사용자 참고 화면(KOS 수납 목록: 「카드 × · 현금 × · +2 …」 모양 · 넘치면 「+n」) |

모바일 390 도 맞춰라(모달 = 화면 가득 또는 아래에서 올라오는 판 — 네가 정하고 리포트에 · 접기 · 펴기는 카드에서도).

## 3. 장면

v4 장면 전부 유지 + T6 접기 · 펴기(접힌 줄 · 펼친 줄) · T7 상태 드롭다운 열림 · 칩 셋 · 「+n」 · T4 를 모달로 다시 찍기 · 모바일 T4 · T6.

## 4. allowed_paths

- `orchestration/work/day-agency-request/design/20261127_에이전시요청_v5.html` (새 파일)
- `orchestration/work/day-agency-request/design/agency-v5-*.png`
- `orchestration/work/day-agency-request/agency-design-5-report.md`

다른 파일 · 코드 레포 수정 금지. 커밋 · push · PR 금지. 새 색 0.

## 5. 리포트

v4 와 같은 ① ~ ⑤ 형식. ⑤ 는 v4 질문 중 아직 열린 것 + 새 질문만(금액 · 집계 규칙은 스펙 단계라 다시 쓰지 말고 「v4 ⑤ 8 ~ 14 그대로」 한 줄로).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.**

- **커밋·push·PR 하지 마라.**
- 끝나면 preamble 의 `worker_done` 명령(Task · Dispatch ID 그대로)과 아래 (2)를 **모두** 실행한다.

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] designer 완료 — 에이전시 요청 페이지 시안 v5. 상세는 인박스." --enter
```

- 막히면: `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] designer: <질문>" --enter`
