# planner — SPEC 고침 1(검수 1 WARN 5 · 코디 기본값 + 사용자 결정)

같은 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec` · 같은 8 파일 범위. 근거 = `review-doc-1-report.md`(같은 폴더). 끝나면 `planner-1-report.md` 끝에 「## 고침 1」 절(지적 ↔ 고친 줄 표).

## 사용자 결정 (12-08)

- **OQ-D80 닫음** — 예약 상세 「예약 정보」 **유입채널 아래** 보기 전용 두 줄: 「귀가희망시각」(`visit.desired_discharge_at` · `HH:MM`) · 「희망시술」(`visit.desired_procedure_note` · 여러 줄 그대로). 라벨 = 등록 창 라벨 그대로. 값 없음 = 다른 줄과 같은 「—」. 모든 단계 · 웹 · 앱(앱 JSON 에 싣는다 — 007 `:617` 「싣지 않음」 고침 · 003 짝). 이 줄을 고치는 동작은 없음(고치기 = [예약 변경] — 지금 [예약 변경] 창에 두 칸을 넣을지는 결정 없음 → 새 OQ 한 줄).

## 코디 기본값 (검수 지적)

- **W1** `customer_not_linked` 「지금 코드 이름」 삭제 → 고객 차트 편집 `customer_profile.save()` 와 같은 409(코드 이름 없음 · 같은 글자 「연결된 고객 정보를 확인할 수 없어요.」 — 코드 근거 그대로 인용).
- **W2** 연결 없는 병원 D5 = 고객 차트 편집과 같음 — **DAY 에 바로 저장 · confirmed**(503 아님). 근거 = 「같은 경로」(Rule 19 · `customer_profile.save()` `connection is None` 갈래).
- **W3 + OQ-Q44 닫음** — 대행사 요청 확정 복사: **요청 값이 있을 때만 덮음 · null · 표 밖 코드(zh-Hant · th · vi) · 빈 글 = 고객 · 방문 값 건드리지 않음.** 008 ② · Rule 15 · 000 OQ-13-3 문장을 이 한 규칙으로.
- **W4** 등록 창 통역(기존 고객) = **서버 검사를 통과해 쓰기 큐에 넣는 같은 트랜잭션에서 저장 · 400 / 409 = 저장 안 함** · KOS 결과(W3 failed)와는 무관. 케이스 한 행 추가.
- **OQ-D84 닫음** — 「‹ 동행 추가」 머리 누름 = 원래 메뉴(세 줄)로 돌아감(시안 `data-day-res-ctx-back`).
- **D83** 열어 둠 · OQ 「지금」 칸에 「내국인 이름 = 고객 차트 「기본 정보」 편집」 한 줄.
- 참고 1 · 2 · 3 — 007 `:176` RB-06 오른쪽 「지정 의사」 → 출처 표기 정리(「지정원장(옛 지정 의사)」 등 한 이름으로) · 006 `상담대기2.har` 경로 확인 · Rule 20 은 그대로.

## 검증

lint `--strict` products/day ERROR 0 · 바뀐 문장마다 근거(검수 W# · 사용자 결정 12-08).

끝나면 (2) 터미널 주입만:
`orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] planner 고침 1 완료 — <한 줄>" --enter`
