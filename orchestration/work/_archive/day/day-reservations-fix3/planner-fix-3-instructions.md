# planner — SPEC 고침 3(추가 수정 E1 ~ E5 · 사용자 12-08)

같은 워크트리 `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec`(draft PR #981 · 커밋 · push 해서 같은 PR 에 얹어라 · 머지 금지). 결정 정본 = `_RESUME.md` §2 「추가 수정(기획 피드백 E1 ~ E5)」 행. 승인 시안 = `design/fix3-review.html` 「추가 수정」 탭 · `design/E1-after.html` · `E2-after.html` · `shots/E1-after.png` · `E2-after.png`. 끝나면 `planner-1-report.md` 끝에 「## 고침 3」(결정 ↔ 고친 줄 표).

## 바꿀 것

- **E5 통역 = 예약(방문) 칸** — T2 「고객 FK」 뒤집음(이력 남기고): `visit.interpreter_language_code`(FK → `interpreter_language.code` · null = 통역 불필요 · DAY 에만 · KOS 안 보냄) · `customer.interpreter_language_code` 없앰(migration 0045 안에서 — 아직 배포 전) · 등록 창 통역 처음 값 = 「통역 불필요」(고객 값으로 채우지 않음 · RB-11 도 같음) · 예약 상세 고객 칸 「국적/통역」 → **「국적」** · 예약 정보 **귀가희망시각 아래 「통역」 줄**(값 없음 = 「—」 · 웹 · 앱) · D5 고객 정보 수정에서 통역 빠짐 · W4(큐 트랜잭션 통역 저장) → 예약 칸이라 등록 쓰기와 같은 흐름으로 정리 · 008 대행사 확정 복사 = 그 방문 통역(값 있을 때만 덮음 그대로) · 앱 JSON `customer.interpreterLanguage` → `reservation.interpreterLanguage{code, name} | null`.
- **OQ-D79 닫음** — [예약 변경] 창(U-1 바꾸기 모드)에서 **통역 · 귀가희망시각 · 희망시술** 고침. 통역 · 희망시술 = DAY 만. 귀가희망시각 = KOS `update-reservation` 의 `desiredDischargeDateTimeUtc` — 근거 없으면 **코드 단계 KOS DEMO 실물 확인을 완료 조건**으로(새 OQ 아님 · 완료 조건 한 줄).
- **E3 SNS** — D5 고객 정보 수정에 **SNS 한 줄**(종류 셀렉트 「선택 · 카카오톡 · 라인 · 인스타그램 · 왓츠앱 · 위챗 · 기타」 + 계정 인풋) · KOS `snsInfo{snsType, accountId}` · DAY `customer.sns_type` · `sns_account_id`(지금 칸 · `enums/customer.py SnsType` · `emr/kos/mapper_personal.py` 의 `SNS` 경로 — 코드 근거 인용) · `profile` 쓰기에 실림 · 보기 화면 연락처 아래 「SNS」 줄 = `{종류} · {계정}` · 비면 「미입력」. 화면 글자 = 위 종류 이름 그대로.
- **E3 줄 맞춤** — 수정 중 두 칸 줄(연락처 · SNS · 생년월일/성별) = 반반(1fr 1fr) · 칸 사이 같은 간격 · 국적 = 한 칸 전체.
- **E1** 동행 추가 목록 국적 = 코드(CN) 대신 **한글 국적 이름**(지금 국적 이름표 그대로).
- **E2** 예약 상세 「유입채널」 → **「유입 경로」**(등록 창 라벨과 같음 · 쓰는 곳 전부 · 앱 포함).
- **E4** 문진 진행 줄 「고객이 입력 중 · 날짜 시각」 → **초진 문진 줄 값**으로(「입력 중 · YYYY.MM.DD HH:MM」 · 진행 줄에서는 뺌) · [문진 QR] 은 지금처럼(제출 전까지 보임 · 같은 링크 다시 씀 — D44) · 웹 · 앱.

## 검증

lint `--strict` products/day ERROR 0 · 바뀐 문장마다 근거(사용자 12-08 E# · 결정 행). 결정 표 · 시안에 없는 글자 짓지 마라.

끝나면: `orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] planner 고침 3 완료 — <한 줄>" --enter`
