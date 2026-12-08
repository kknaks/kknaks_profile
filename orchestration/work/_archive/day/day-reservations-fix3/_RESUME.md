# 재개 노트 — day-reservations-fix3 (day)

**지금**: dev 배포 끝 — #345 `3be71269`(11:15 UTC) · #346 `c7fbba19`(12:45 UTC · 고침 6 · 7 F1 ~ F10 · 사용자가 머지) · **로컬 전체 시험 4074 passed(c7fbba19)** · PR CI 는 시간 초과(1200초 · 러너 느림)로 끊김 → dev 사용자 E2E 다음 피드백 대기 · 앱 배포 나중
**다음**: 재개하면 ① `git fetch` 로 origin/dev 움직임 확인(움직였으면 rebase · alembic 0045 가 head 다음인지) ② 로컬 QA 할지 / 건너뛰고 PR → dev 서버 배포(0045) → dev 사용자 E2E 할지 사용자에게 한 줄 확인(코디 추천 = 건너뜀 · 로컬 스택 = 도커 부하 · KOS 공유 계정 5기기 · `day-kos-socket` 스택 확인 먼저) ③ 앱 배포는 나중(사용자)

세팅: `scripts/new-work.sh day day-reservations-fix3` · 설정 SSOT `config/projects/day.json`
코디handle: `term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- 코디(profile): `/Users/kknaks/orca/workspaces/kknaks_profile/수정` · 브랜치 `kknaksss/수정` — researcher · designer 가 이 트리에 탐(직렬만)
- 스펙(mediness): `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec` · 브랜치 `kknaksss/day-reservations-fix3-spec` · base `45a2e7e3`
- 코드(CENTURION_DAY): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix3` · 브랜치 `kknaksss/day-reservations-fix3` · base `origin/dev` `d855df18`(alembic head 0044) — 브리프 be · fe · app · review 깔림(채우기 전)
- (옛) 코드 워크트리: 없었음 — SPEC 발주 때 만든다(코드 base = 그때 `origin/dev` 최신 · 조사 기준 `ec663a8b` · 스펙 기준 `45a2e7e3`)
- 시안 기준판: `reference/2026-12-03-day-design/`(dev `d3a54894`) · 예약 화면 = `pages/status/reservation-board/`

## 1. 지금

- [ ] (정지 뒤) QA 로컬 e2e 여부 확인 → 코드 PR(→ dev) → dev 서버 배포 → 사용자 E2E(2루프)
- [x] 고침 4 → 코디 직접 확인 통과
- [!] 워커 터미널(be · fe · app · planner)은 살려 둠 — 재개 때 `orca terminal list` 로 살아 있는지 먼저
- [x] code 검수 3 = FAIL 1(F1 안 바뀐 귀가희망시각 400) · WARN 3 · N 3 · 시험 297 · arch 395 · mypy 0
- [x] 코드 고침 3 세 층(KOS DEMO ①~④ O · 비움 = 빈 글) · 코디 직접 mypy 967 0 · ruff OK · architecture 395 → QA 로컬 e2e → PR · dev 서버 배포(앱 나중)
- [x] planner 고침 4 + Delivery v2(SPEC `f7cc09ce` · PR head `73345010` · #340 ~ #342 contract v2 · `delivery-2-report.md`) · 사용자 재승인(구두)
- [x] reviewer_doc 검수 3 = WARN(W1 E4 글자 원천 · W2 옮기기 키 없음 · W3 반쪽 저장 케이스 · W4 ~ W6 옛 문장) · 코디 기본값 W1 = 서버 값 · W3 = 기본값 2 + 케이스 → 코드 고침 3(be · fe · app) → code 검수 → QA 로컬 e2e → PR · dev 서버 배포(앱 나중)
- [x] 추가 수정 시안 승인 12-08(아티팩트 v4 · 두 칸 줄 반반)
- [!] 도커 12-08 멈춤 → 코디가 Docker 내리고 다시 올림(backend 강제 종료 · 컨테이너는 그대로)
- [x] 고침 2 → 코디 직접 mypy 965 0 error · architecture 395 passed
- [x] reviewer code 검수 2 = FAIL(N1 한 줄) · 검수 1 지적 전부 닫힘
- [x] be · fe 고침 1(architecture 395 passed — 코디 직접) → 재검수 → 코디 e2e → 사용자 E2E(2루프)
- [x] reviewer 코드 검수 1 = FAIL 3 · WARN 9(`review-code-1-report.md`) · 코디 기본값: W1 = disabled(사라짐 아님) · W2 = 수정 중 입력 보존 · W3 = attach 때 복사 · W4 = 이번 안 함 · W7 = 빈 option 「선택」 · W8 = 키 있을 때만 · W9 = 그대로
- [x] code 1루프 — be(A → C → B · migration 0045 · KOS 실물 3) · fe(A → C → B) · app(C → B) → 보고 `code-1-<층>-report.md` → reviewer 검수 → 코디 e2e → 사용자 E2E(2루프)
- [!] 이슈 #340 ~ #342 receipt 적용 = 사용자(구두 승인 12-08)
- [x] planner Delivery 1 → `delivery-1-report.md`
- [x] 사용자 Delivery 묶음 승인 12-08
- [x] reviewer_doc 검수 2 = WARN(N1) → planner 고침 2(`planner-fix-2-instructions.md`) 코디 확인으로 닫음
- [x] planner 고침 1 · designer 고침 3(아티팩트 v2 — 상세 두 줄)
- [x] reviewer_doc 검수 1 = WARN(FAIL 0 · W5) → `review-doc-1-report.md`
- [x] planner SPEC 개정 1 → `planner-1-report.md`(확인 권장 OQ-D80 · D83 · Q44 · R50 · D85)
- [x] **시안 승인 12-08** — 아티팩트 https://claude.ai/artifact/TyMaNAWJypRpJqgSeQAXNN(`design/fix3-review.html` · 13장면 지금|바뀐 것)
- [x] designer 고침 2(`design-2-instructions.md` — D2 수정 꼴 28px 줄 · 예약 메모 안내 · 귀가희망시각 목록 · D5 dev pick CSS · B1 gray-200 유지) ← 시안 1 done 13장면 — `design/reservations-fix3.html` · `design-1-report.md` → 코디 렌더 확인 → 아티팩트로 사용자 승인
- [!] 시안 승인 = 사용자 게이트. 승인 뒤 스펙부터 코드
- [!] 순서(사용자 12-08): 조사 → 시안 → 시안 승인 → 스펙 → 코드

## 2. 결정 (SoT)

### 피드백 표 (2026-12-08 사용자 dev 실사용 · 굵게 = 코디 추천을 사용자가 「응」으로 받은 것)

**예약 등록 모달**

| # | 바꿀 것 |
|---|---|
| R1 | 예약 시간 = 시작 시각 하나만(「14:00 - 14:30」 구간 글자 없앰) · 목록 간격 = 고른 예약그룹의 시간 단위(30분이면 14:00 · 14:30 · 15:00) · **지난 시각도 목록에 보임**(B1) |
| R2 | 「지정 의사」 → 「지정원장」(D3 과 같은 말) |
| R3 | 예약 정보에 칸 3개 추가: 희망시술(텍스트 에어리어) · 귀가희망시각 · 통역필요(셀렉트). **귀가희망시각 = 시각만(날짜는 예약일)** · **희망시술 · 귀가희망시각 = 예약 단위 DAY DB** · 통역 = T 표 · **셋 다 KOS 안 보냄** · **칸 순서 = 그룹 · 유입 · 원장 / 귀가희망시각 · 통역필요 / 희망시술 / 예약 메모** |

**예약 현황판**

| # | 바꿀 것 |
|---|---|
| B1 | 지난 시간에도 [+] 예약 추가 가능 · 배경만 달리해 지난 시간으로 보이게 · **지난 날짜도 같은 규칙** |
| B2 | 카드 메뉴 [동행 추가] = 옆에 따로 뜨던 팝오버 없앰 · 같은 메뉴 상자 안에서 「‹ 동행 추가」 머리 + 같은 시간 예약 목록으로 내용만 바뀜(없으면 「같은 시간 예약 없음」) |

**예약 상세 모달 (상태별)**

| # | 바꿀 것 |
|---|---|
| D1 | **예약 상태에서만** 바닥 [상담사 선택] · [관리실 선택] 뺌 · 접수 상태부터는 지금처럼(접수 상태 바닥에 이미 있음 — 스크린샷 확인) |
| ~~D2~~ | ~~시술 목록 옆 [시술만 진행] 체크박스 먼저~~ → **안 함**(12-08 사용자 「상담 + 시술이 있을 수 있어서 지금 플로우가 맞네」) · fix2 #14 그대로 |
| D3 | 「의사 지정」 → 「지정원장」 · **이 말 쓰는 곳 전부**(웹 · 앱 · /agency · 이전 방문 카드) |
| D4 | [여권 스캔] → 신분확인 줄 오른쪽 · [문진 QR] → 초진 문진 줄 오른쪽 · 문진 QR 은 「작성 필요」 · 「6개월 경과」면 재진에도 보임 |
| D5 | 이름 옆 오른쪽(비게 된 자리)에 [고객 정보 수정] · 누르면 **그 자리에서** 인풋 · 셀렉트(창 안 띄움) · 고칠 칸 = 성명(여권) · 연락처(국가번호 + 번호 · `phoneFormat`) · 생년월일/성별 · 국적/통역 · 안 고치는 칸 = 신분확인 · 초진 문진 · 건강정보 · 수정 중 그 자리 [취소] [저장] · **모달 크기 · 줄 높이 · 텍스트 에어리어 높이 · 너비 안 변함** · **모든 상태에서 보임** · KOS 쓰기 = 기존 `services/customer_personal.py`(통역은 빼고) |
| D6 | 초진 문진 = 늘 「제출됨 · 2026.11.30 14:46」 날짜 + 시각 · **「입력 중」도 같은 꼴** · 웹 · 앱 |
| D7 | 국적/통역 줄 = 저장된 통역 값 그대로(「외국인 = 통역필요」 추정 없앰) |

**통역 언어**

| # | 정한 것 |
|---|---|
| T1 | 언어 테이블 새로(통역 언어 목록) · 처음 행 = 영어 · 일본어 · 중국어 · 광둥어 · 칸 = 코드 · 화면 이름 · 순서(언어 늘면 행 추가 · 배포 불필요) |
| T2 | 고객 → 언어 FK(비면 통역 불필요) · DAY 고유 값 · KOS 안 보냄 · **코드 값은 대행사 요청 `interpreter_language` 와 맞춤** |
| T3 | 「미국 / 영어」 · 비면 국적만 |
| T4 | 입력 = 예약 등록 R3 · 예약 상세 D5 · 둘 다 언어 테이블 목록 |
| T5 | **기존 고객 = 빈 값으로 시작(추정 채움 안 함)** → 지금 「통역필요」로 보이던 외국인은 국적만 |

### 코디가 확인한 사실 (12-08 · dev `ec663a8b`)

- D6: 「제출됨 · HH:MM」 = 고객 마지막 문진(`services/questionnaire_reads.py:39` · 방문 무관) · 웹 `services/displays.py:571` · 앱 `app/lib/core/reservation_copy.dart:83` · 날짜 없음 → 며칠 전 제출도 오늘처럼 보임
- D5: KOS 개인정보 고치기 경로 있음 `services/customer_personal.py`(시스템 계정 읽기 → 바뀐 칸을 직원 토큰으로)
- D7 · T: 「통역필요」 = 외국인이면 무조건(`templates/partials/reservations_detail.html:130`) · 저장 값 없음 · DAY 통역 값은 대행사 요청 `models/reservation_request.py:130 interpreter_language` 뿐 · KOS 예약 쓰기 칸 = 시간 · 그룹 · 원장 · `funnel` · `reservationMemo` · KOS HAR(고객예약접수시술 · 고객정보조회)에 통역 칸 없음(`translation` = 상품명 다국어뿐)
- 6개월 문진 = 11-27 day-reservations-fix F4(마지막 제출일 · 재진 적용 · env · 「6개월 경과」)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-08 | slug `day-reservations-fix3` · 위 표가 범위 | 사용자 「예약 현황 수정 해야해」 → 피드백 나열 |
| 2026-12-08 | D2 안 함 | 사용자 「상담 + 시술이 잇을수 잇어서 지금 플로우가 맞네」 |
| 2026-12-08 | D5 추천(고칠 칸 · 안 고칠 칸) 받음 | 사용자 「응 추천으로 바꾸면 될듯」 |
| 2026-12-08 | D6 = 늘 날짜 + 시각 | 사용자 「날짜 시간으로 해야 하지 않아? 기본으로」 |
| 2026-12-08 | 통역 = 언어 테이블 + 고객 FK · KOS 안 보냄(~~enum~~ → 테이블) | 사용자 「통역 필요에 붙을 언어 테이블값」 · 「그렇게 하자」 |
| 2026-12-08 | **조사 뒤 최종 판단(추천 그대로)**: ① 귀가희망시각 = **KOS 칸으로 보냄**(기존 `visit.desired_discharge_at` · `writes.py:109 BANNED_TOP` 에서 `desiredDischargeDateTimeUtc` 풀기) — R3 「셋 다 KOS 안 보냄」 중 귀가희망시각만 뒤집음 ② 통역 언어 ≠ KOS 고객 언어(`customer.language`) — 다른 칸 · 화면 이름 「통역」/「고객 언어」 ③ B1 = **오늘의 지난 시간만** 엶 · 지난 날짜는 KOS 데모 실물 확인 뒤(「지난 날짜도 같은 규칙」 뒤집음) · 나머지 research-1 §13 17건 = 추천값 | 사용자 「응」 |
| 2026-12-08 | **시안 승인**(`design/fix3-review.html` · 아티팩트 TyMaNAWJypRpJqgSeQAXNN · 고객 칸 28px 줄 · 지난 시간 gray-200) → 스펙부터 | 사용자 「응 좋아 이렇게 가자」 |
| 2026-12-08 | **OQ-D80**: 예약 상세 「예약 정보」 유입채널 아래 보기 전용 「귀가희망시각」 · 「희망시술」(값 없음 「—」 · 웹 · 앱) | 사용자 「추천으로 가자」 |
| 2026-12-08 | 검수 1 코디 기본값: W1 고객 차트 편집과 같은 409 · W2 연결 없음 = DAY 바로 저장 · W3+Q44 요청 값 있을 때만 덮음 · W4 큐 넣는 트랜잭션에서 통역 저장(400/409 = 안 함) · D84 ‹ = 메뉴로 · D83 열어 둠 | `review-doc-1-report.md` · 사용자에게 알림 |
| 2026-12-08 | SPEC PR 머지 안 함 · Delivery 큰 묶음 3(A 예약 등록 · 통역 데이터 / B 현황판 / C 예약 상세 · C 는 A migration 뒤) · 테스트 건드린 것만 · KOS 데모 실물(R50 · D85) 완료 조건 | 사용자 「응 !!」 |
| 2026-12-08 | **추가 수정(기획 피드백 E1 ~ E5)**: E1 동행 추가 국적 = 한글 이름 · E2 「유입채널」 → 「유입 경로」 · E3 고객 정보 수정 = 연락처 한 줄 + **SNS 한 줄**(KOS `snsInfo` · DAY `sns_type` · `sns_account_id` · 종류 = 선택 · 카카오톡 · 라인 · 인스타그램 · 왓츠앱 · 위챗 · 기타) · E4 「입력 중 · 날짜 시각」 = 초진 문진 줄 · QR 은 지금처럼(같은 링크) · **E5 통역 = 예약(방문) 칸**(~~T2 고객 FK~~ 뒤집음 · migration 0045 고침 · 「국적/통역」 → 「국적」 · 예약 정보 귀가희망시각 아래 「통역」 줄 · D5 에서 통역 빠짐) · 등록 창 통역 처음 값 = 「통역 불필요」 · **OQ-D79 닫음 = [예약 변경] 창에 통역 · 귀가희망시각 · 희망시술**(귀가희망시각 KOS update 실물 = 코드 완료 조건) | 사용자 「5번은 예약에 종속」 · 「연락처 한 줄 sns 한 줄」 · 「응」 |
| 2026-12-08 | 남은 것 그대로: OQ-D82 앞날 바닥 줄 = 비움 · OQ-A96 앱 회색 = 지금 값 · D83 내국인 이름 = 고객 차트 · 지난 날짜 = 막힘 유지 | 사용자 「다 그대로 둬도 돼」 |
| 2026-12-08 | planner 고침 3 기본값 1 ~ 6 받음(연락처 = 휴대폰만 · [예약 변경] DAY 칸 바로 저장 · D87 계정만 있고 종류 없음 = 400 · A98 앱도 SNS 줄 · E4 입력 중만 옮김 · 귀가희망시각 비우기 = 실물) | 코디(`planner-1-report.md` 「고침 3」) |
| 2026-12-08 | Delivery v2(#340 · #341 · #342) 재승인(구두 · receipt = 사용자) — planner 갱신 끝나면 바로 코드 고침 3 | 사용자 「응 승인할게」 |
| 2026-12-08 | **고침 5**: 남은 시술권 + 상담 = [상담 대기] 때 「오늘」 체크 시술권을 KOS 시술 작업으로 같이 넣음 · 체크 없음 = 그대로 · 시술만 = 그대로 · 이번 작업에 넣고 함께 배포 · KOS 순서 = 실물 | 사용자 「이거 까지 고치고 가자 · 다른 사람이 배포한다고 해서」 |
| 2026-12-08 | SNS = 연락처와 같은 권한(can_view_phone)일 때만 보임 · 수정 칸도 · 권한 없는 저장은 SNS 안 건드림 | 코디 기본값(rebase 때 dev 연락처 가림과 맞춤) · 사용자에게 알림 |
| 2026-12-08 | 열린 것 추천값으로 전부 닫음(굵게) · 순서 = 조사 → 시안 → 승인 → 스펙 → 코드 | 사용자 「응 조사하고 우리 시안 업데이트 하고 그다음에 시안 승인 나면 스펙 부터 코드 하자」 |

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| researcher | `term_244cd5cb-24c9-4968-81d7-1645a9fbfdde` | `task_56e2d3635e14` | `ctx_76c1f76ff69a` | `day-reservations-fix3-research-brief.md` | 완료 · 릴리스 |
| designer | `term_cb973142-3c55-48a4-ab04-b93ad26f0627` | `task_05476c3c9799` | `ctx_5925984e8326` | `day-reservations-fix3-design-brief.md` | 완료 · 릴리스 |
| planner | `term_86f8c81b-4837-4a5b-a670-a6a84e45e6d8` | `task_8b8ddfea2987` | `ctx_8c047b5ce788` | `day-reservations-fix3-spec-brief.md` | Delivery 1 완료 · 유지 |
| reviewer_doc | `term_2fedc6c8-90fe-45d2-b8fa-0bb3f352568b` | `task_f50be9989e6a` | `ctx_91d72979a094` | `day-reservations-fix3-review-doc-brief.md` | 검수 1 완료 · 릴리스 |
| designer(고침 3) | `term_73b14581-ca02-41ce-aca4-d1f4fb10ac21` | `task_d92bce2aa721` | `ctx_511a58e5abf2` | `design-3-instructions.md` | 완료 · 릴리스 |
| reviewer_doc(검수 2) | `term_8f8386e6-d6d0-417d-87f0-d73658950b63` | `task_c867805494b0` | `ctx_721bd96ab829` | `review-doc-2-instructions.md` | 완료 · 릴리스 |
| backend | `term_bc6d5503-65fa-426b-8a7c-6495d9322a39` | `task_3a9d1070cd77` | `ctx_4cac09ddc4a8` | `day-reservations-fix3-be-brief.md` | 완료(유지) |
| frontend | `term_60f4bf52-6183-46e1-ac61-d110948d2cfd` | `task_e6839b2a3fa5` | `ctx_11d0ce7f9cfc` | `day-reservations-fix3-fe-brief.md` | 완료(유지) |
| mobile | `term_c2e72b78-54bc-468a-95fa-633ee82b951c` | `task_9890e0ca5b9e` | `ctx_d9b1087514cf` | `day-reservations-fix3-app-brief.md` | 완료(유지) |
| reviewer(code) | `term_e154cfc8-db85-4aa8-9e93-3f4a17cb1ed1` | `task_b6609f923c4c` | `ctx_8c3d62cb7426` | `day-reservations-fix3-review-brief.md` | 검수 1 완료 · 릴리스 |
| reviewer(code 2) | `term_2e4d9784-7e2c-4f74-a7a3-7fa70b7fcb33` | `task_511b8366ef78` | `ctx_e99a09da2f31` | `review-code-2-instructions.md` | 완료 · 릴리스 |
| reviewer_doc(검수 3) | `term_5a2eb721-be26-4758-adb1-4a97bc86566a` | `task_d82a897e773f` | `ctx_3077e770c13e` | `review-doc-3-instructions.md` | 완료 · 릴리스 |
| reviewer(code 3) | `term_d93040e9-397e-45a3-b3a9-3df2635715ea` | `task_43d1ecc14104` | `ctx_155529776b19` | `review-code-3-instructions.md` | 완료 · 릴리스 |

Run: `run_d660c44acddb`

## 4. 산출물

- spec PR: mediness#981(draft · 미머지 · `ccc55604` + 발행 `53157cf0`)
- code PR: CENTURION_DAY#345(→ dev · 스쿼시 `3be71269` · 머지 12-08 · TX001 고침 `93a3048a` 포함)
- Delivery: CENTURION_DAY #340(A) · #341(B) · #342(C)
- 시안: https://claude.ai/artifact/TyMaNAWJypRpJqgSeQAXNN(`design/fix3-review.html` v2)
- 리포트: `research-1-report.md` · `design-1-report.md` · `planner-1-report.md` · `review-doc-1/2-report.md` · `delivery-1-report.md`

## 5. 이력 (최신이 위)

- `2026-12-08` code 1 세 층 done · KOS DEMO 실물 3 O(be 가 local 로그인 — 사용자 로컬 스택 옛 KOS 세션 1개 해제됐을 수 있음) · 코디 발견 PUT customer ProfileRejected 미처리 → fe 고침 · reviewer 발주
- `2026-12-08` 시안 1 done(13장면 · `design-1-report.md`) → 코디 렌더 확인: D2 브라우저 기본 select · 연락처 겹침 → 고침 2
- `2026-12-08` 조사 1 완료 · 코디 확인(`visit.desired_discharge_at` · `writes.py:109 BANNED_TOP` · `customer.language` 고객 차트 편집 · `APP_LANGS`) · 사용자에게 ①~③ 물음
- `2026-12-08` slug 생성 · 피드백 표 닫음 · researcher 조사 1 발주
