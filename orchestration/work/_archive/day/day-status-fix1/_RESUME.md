
# 재개 노트 — day-status-fix1 (day)

**지금**: **prod 배포 끝** `62ae72a5`(12-09 저녁 · migrate 0040→0047 · stg gate = skip_checks 우회(사용자 지시)) · 명동점 도면 반영(방 18 · 타입 시술실 · 정원 20) · 명동점 12월 근무표 521칸(오늘 19명) · dev 데모 근무표 537 · 롤백 = runbook §4(639801ef)
**다음**: 사용자 화면 확인(prod 원내 현황 · 문진) → 마감(archive-work · 회고 · 스펙 PR #987 처분 · Delivery 마감)

세팅: `scripts/new-work.sh day day-status-fix1` · 설정 SSOT `config/projects/day.json`
코디handle: `term_575e3f80-595d-481a-8578-87443433e0f3`

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- 코디(profile): `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황` · researcher 탐
- 스펙(mediness): `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec` · `kknaksss/day-status-fix1-spec` · base `667bc495`
- 코드(CENTURION_DAY): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` · `kknaksss/day-status-fix1` · base origin/dev `4a507d0c`


## 1. 지금

열린 것만 둔다. 닫히면 지우고 §5 이력으로 내린다.

- [~] researcher — 버그 7건 원인 조사(브리프 표 §2 · 스샷 shots/)
- [ ] 리포트 → 사용자 보고 → 고칠 범위 결정 → 스펙(SPEC-007/010/011) → 코드
- [!] 발주는 사용자 승인 뒤 · 로컬 DAY 스택 금지(DEMO 공유)

## 2. 결정 (SoT)

### 수정 범위 표 (2026-12-09 사용자 확정 · 다시 열지 않는다)

**A. 고객 정보 입력 모달 셋 — 같은 기준**
대상 = ① 예약 카드 모달(`reservations_detail.html` · 예약 · 접수 · 상담 · 시술 · 귀가 전 단계 · [고객 정보 수정]) ② 예약 등록 창 신규 고객 입력(`reservations_book.html`) ③ 고객 차트 기본 정보 수정(`customer_info_editor.html`)

| # | 바꿀 것 |
|---|---|
| A1 | 성명 칸 잘림 없음(① 「L..」) — A4 두 칸 줄로 해결 |
| A2 | 국가번호 목록 항목 한 줄 · 목록 폭 = 트리거 이상 글자만큼 — **공용 콤보 부품**(`day.js` placePop · `.day-combo__opt`)에서 고침 · 쓰는 화면 전부 렌더 검수 |
| A3 | 두 칸 줄 = 진짜 반반(1fr 1fr · SPEC-007 1040 대로) — 연락처 · SNS · 생년월일/성별 · 성명/발음 줄의 오른쪽 칸 시작선 하나 · 칸 안 글자 들여쓰기 같게(입력 = 콤보) · 세 모달 같은 기준 |
| A4 | **발음 줄 = 모든 고객** — 외국인 `성명(여권)/발음` · 내국인 `이름/발음` 한 줄 두 칸 · 발음 선택값(보기 빈 값 `—` · 수정 빈칸 허용) · 칸 = 기존 `customer.name_pronunciation`(KOS `phoneticName` · 쓰기 경로 기존 `visitor_personal`) · ① 보기 · 수정 · 저장 · 허용 칸 추가 · ②③ 은 있음(배치만 맞춤) |
| A5 | 예약 일시 = 시작 시각만(`2026.12.09 16:00`) — 웹 ① 전 단계 + 앱 예약 상세 · 서버 `reservation.end` · ext API `end` 는 그대로 · SPEC-007 U-4 · 고침 19 R1 「범위 유지」 뒤집음 |
| A6 | 생년월일 빈 칸 안내 글자 잘림(「YYYY.MM...」) 없음 |

**B. 원내 현황 · 시술실 관리**

| # | 바꿀 것 |
|---|---|
| B1 | 원내 현황 방 칸 붙은 직원 배지 = **그 직원 직무(role) 이름** · 고정 「원장」 「실장」 폐기(간호 · 피부관리와 같은 방식) · SPEC-011 줄 142 개정 |
| B2 | 직원 목록 직무 묶음 순서 — 태그 순서 밖 직무(관리자 등)는 지금처럼 뒤(변경 없음 · 확인만) |
| B3 | 원내 현황 도면 깜빡임 없음 — ① 도면 자리 놓기를 끼운 직후(그리기 전)로 ② 판 번호로 같은 판 신호 건너뜀 ③ 바뀐 방만 갈아 끼움(n분 글자는 비교에서 뺌 · 화면 계산) ④ 다른 날짜 `reservation` 신호는 원내 현황이 무시 |
| B4 | 시술실 관리 — 동기화 신호 안 받음(지금 그대로) · 자리 놓기 끼운 직후로 · 방 누르기 · 구역 탭 = 사이드만 받기(도면 · 줌 · 편집 선택 · 스크롤 유지) · 저장 뒤는 전체 교체 유지 |


**C. 근무표 · 원내 현황 출근(사용자 12-09 「같은 PR · 버그」)** — 원천 `staff-roster-paste.md` · 조사 `staff-roster-research.md`

| # | 바꿀 것 |
|---|---|
| C1 | 새 표 `work_shift_type`(병원별 근무 유형 · id · hospital_id · name · group PG enum `work · half · welfare_half · off` · start_time · end_time NULL · sort_order · Timestamps) + 기본 행(종일 · 직접 입력 · 오전/오후 반차 · 오전/오후 복지 반차 · 휴무 · 휴가 · 대체 휴무) — 사용자 「enum + 관계」 |
| C2 | 새 표 `staff_work_day`(hospital_id · staff_id · work_date · kind PG enum `work · day_off · leave · substitute_off` · shift_type_id FK NULL · shift_name · start_time · end_time 스냅샷 · original_work_date · note · source PG enum `import · manual` · live_unique(hospital, staff, date)) · migration 0046 |
| C3 | 넣기 명령 `python -m runtime.staff_roster --hospital --file [--dry-run]` — `Refs.lookup`(external_ref staff) · JSON 계정 id = get-accounts `data[].id` · 파일 하나 = transaction 하나 · 그 달 `import` 행만 교체 · 못 찾은 직원 ≥1 → 안 씀 · 종료 2 · dry-run 수만 · note 변환(없음 종일 · 오전/오후반차 · 오후복반 = 오후 복지 반차 · 「11시~18시30분」 = 직접 입력 11:00~18:30 · 추가출근 = 종일 + note) · 원문 note · 날마다 memo 버림 |
| C4 | 원내 현황 규칙 6 — 그날 `work` 행 있으면 그 직원만 출근(활성 · 시스템 아님 · 살아 있는 직무 거르기 유지) · 0개면 전원 · `listed_staff()` 한 곳 |
| C5 | dev · local = 데모 근무표(실 12월 꼴 직무 비율 · 씨앗 고정 · `scripts/seed_demo_roster.py` · 출력 JSON 커밋 안 함) · prod = 명동점 12월 실 근무표(배포 뒤 · 사용자 지시 때) |
| C 기본값 | D1 매핑 = 파일 30행 · D2 짝 계정 = 매핑 고른 행만(합치지 않음 · 스펙 예시) · D6 그 달 전체 교체 · D10 월 확정 = OQ · D11 근무표 없는 직원이 붙어도 직원 탭엔 안 더함(계획대로 · 방 칸엔 이름) · SPEC-000 개정 ⑩ 「근무표 표 안 만듦」 뒤집음 |


**D. 문진 /q v2(사용자 12-09 「문진도 같이 가야해」 · 같은 PR #354 · 오늘 저녁 배포)**
- 시안 정본(읽기 전용 · 다른 워크트리 · 미커밋): `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/index.html`(?s=장면)
- 결정 기록: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/orchestration/work/day-chatting/design-feedback.md` F1 ~ F47 + 페이지 구성(F44 · F45 가 마지막: 시작(인사 · 언어 · 동의) → 1 기본 → 2 시술(+언어 · 통역) → 3 건강 [제출] → 4 끝)
- 참고 금지: day-chatting `design-1~4-report.md` · `design/v1~v4`(중간본)
- **D 결정(코디 · 사용자 위임 · 오늘 저녁)**: ① 약관 = KOS 가 주는 대로(DEMO 1개 · 2개 오면 2개 · 시작 화면에 · 필수 표시는 KOS `required`) — F13 ② 이메일 = 기본 정보 필수 칸 → KOS 양식 「이메일」 질문 답으로 채워 보냄 · 서버 스키마 무변경 ③ 필수 = 화면만(건강 8 · 언어 · 동의 · 기본 4) ④ 쪽 묶음 = 한국어 질문 제목(지금 메신저와 같은 방식) · 못 묶은 질문은 시술 정보 쪽 끝에 그대로(잃지 않음) ⑤ 새 글자 번역 = 시안 qv2-text.js 값 ⑥ 금속장치 기타 = KOS 대로 입력 칸 없음 ⑦ 오늘 뺄 것 없음(SNS 아이콘 · 달력 포함) · 서버 필수 검사 · 이메일 DAY 저장은 이번 범위 밖
- 원칙 F13: 질문 · 선택지 · 약관 = KOS 양식 그대로 · DAY = 쪽 나눔 · 순서 · 강제만

**데이터**: dev 이건학 직원 행 둘(관리자 · 원장 · KOS 직원도 둘) = 데이터 문제 — 코드로 합치지 않음(이름 추정 금지).
**진행 방식(사용자 12-09)**: 전체 발주 → SPEC draft PR(**머지 안 함**) → Delivery 이슈 발행 · **승인 receipt 코디가 자동 적용(사용자 위임)** → 코드 구현 → 코드 검수 → QA → 사용자 보고. 배포는 이번 지시에 없음(보고 때 묻기).

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-12-09 | 버그 7건 확정(성명 칸 잘림 · 국가번호 줄바꿈 · 두 칸 줄 정렬=생년월일 기준 · 성명/발음 한 줄(발음 선택값) · 예약 일시 시작만 · 원내 현황 시술 진행 원장 위치 · 도면만 재렌더 깜빡임) | 사용자 E2E 피드백(dev) |
| 2026-12-09 | 조사 워커 발주 | 사용자 「조사 워커 발주하자」 |
| 2026-12-09 | 범위 = 고객 정보 입력 모달 셋(예약 카드 모달 전 단계 · 예약 등록 신규 고객 · 고객 차트 기본 정보) 같은 기준으로 | 사용자 질책 — 「예약 상세만」 표현 오해 |
| 2026-12-09 | 발음 줄 = 내·외국인 모두(`성명(여권)/발음` · 내국인 `이름/발음`) · 컬럼 `name_pronunciation` 재사용 | 사용자 「응 그러니까」 |
| 2026-12-09 | #2 국가번호 목록 = 공용 콤보 부품에서 고침(전 화면 렌더 검수) | 사용자 「왜 예약 상세에만」 |
| 2026-12-09 | #8 추가 — 생년월일 placeholder 「YYYY.MM...」 잘림 | 스샷 09 |
| 2026-12-09 | planner OQ 기본값 전부 채택(D89 ~ D96 · HB-15 · RS-28 = 구역 탭은 도면도 바꾸되 자리 놓기 끼운 직후) | 코디 — 사용자 위임(「승인 자동」) · 보고 때 알림 |
| 2026-12-09 | 검수 1 WARN 처분: W1 방 상세 시술 섹션 [원장] = 직무 이름(상담 섹션 역할 글자 그대로) · W2 구역 탭 = 도면도 바꾸되 끼운 직후 자리 놓기 · W3 문장 · W4 직무 없음 = 배지 없이 이름만 · OQ-D95 등록 창 칸 짝 = 기본값 | 코디(사용자 위임 · B1 원칙) |
| 2026-12-09 | 검수 2 처분: W1 `work_shift_type.aliases` text[] · `is_default` bool 지금 넣음(다음 주 테이블 안 바꿈) · note 변환 = 이름 · aliases 매칭 · W3 유도 규칙 받음 · 시각 꼴 분 선택 · W2 · W4 문장 | 코디(사용자 위임) |
| 2026-12-09 | **PR #354 배포 = 오늘(12-09) 저녁** — 그 전에 C 까지 검수 · QA 끝내 PR 하나로 준비 | 사용자 |
| 2026-12-09 | push 전 로컬에서 CI 와 같은 전체 검사 통과 필수 | 사용자 |
| 2026-12-09 | prod 설정 = 지금 그대로(임시 prod 메뉴 `menu.py board_only` — 사용자에겐 링크 없음 · 개발자는 주소로 접속해 데이터 확인) · 코드 변경 없음 | 사용자 「링크로는 접속되고 유저만 못 보고」 |
| 2026-12-09 | #6 원내 현황 붙은 직원 배지 = 그 직원 직무(role) 이름 · 고정 「원장」「실장」 폐기 | 사용자 「그 사람 롤을 따라야지」 |

뒤집힌 결정은 지우지 않는다. ~~취소선~~ 을 긋고 같은 행에 뒤집은 날짜와 사유를 남긴다 —
지우면 왜 그렇게 갔는지가 사라져서 같은 논의를 다시 한다.

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| researcher | `term_869e3cec-c632-410b-a81c-706a5a396980` | `task_46f50cab9c0b` | `ctx_7dd93058989c` | `day-status-fix1-research-brief.md` | 완료 · 터미널 retained(소유 자원 없음) |
| planner | `term_3415bac9-6241-4063-83cf-640a16e56dfd` | `task_f2a209fd27c1` | `ctx_0942369fdcf6` | `day-status-fix1-spec-brief.md` | Delivery 1 done(#352 · #353 승인 receipt) · retained |
| backend | `term_01923987-95a8-4327-8ae0-b426b5d4c7be` | `task_790ac26ff718` | `ctx_5870f5137e1b` | `day-status-fix1-be-brief.md` | code 1 done · retained |
| frontend | `term_58a9bef9-e4c7-424c-9cc2-cf671e5230bc` | `task_91c4f20730d6` | `ctx_9f8c91fdf309` | `day-status-fix1-fe-brief.md` | 고침 1 진행(`task_4d7151000412` · `ctx_1accbbdadf5e` · `code-fix-1-instructions.md`) |
| mobile | `term_c30e2d21-77c8-4283-98e7-835ddb3de219` | `task_7c35b8b42be5` | `ctx_608a64a7af7b` | `day-status-fix1-app-brief.md` | code 1 done · retained |
| reviewer(code) | `term_c79142e3-a040-45af-8bc5-bff5dd74adcc` | `task_a015d4dcbed0` | `ctx_c62d130700b0` | `day-status-fix1-review-brief.md` | 검수 1 = FAIL 1 · WARN 4 · 릴리스 |
| qa | `term_36632180-a1d6-44bd-8d92-f00be4b07f90` | `task_5200cf1ca1d4` | `ctx_dfed47bf14a6` | `day-status-fix1-qa-brief.md` | QA 1 = PASS 8 · 릴리스 · 로컬 스택 내림 |
| researcher(근무표 조사) | `term_6be9ac13-dde4-4511-972a-8315e9489b1b` | `task_ca6450733505` | `ctx_b928396f98eb` | `staff-roster-research-brief.md` | 진행 — 별건(근무표 · 구현은 새 slug 권장) |
| reviewer_doc | `term_d4d37570-eae8-46c0-9a6c-d2ab9bfe8b87` | `task_ba2305af9a45` | `ctx_ec4366e3bb64` | `day-status-fix1-review-doc-brief.md` | 검수 1 = WARN 4(FAIL 0) · 릴리스 |

핸들은 세션 재연결로 바뀐다. 바뀌면 **덮어쓴다.** 워커 보고는 dispatch preamble 의 값을 따르므로
여기 옛 핸들을 남겨 두면 어느 것이 산 것인지 판단이 안 된다.

## 4. 산출물

- spec PR: mediness#987(draft · 머지 안 함 · `c321bb9d`)
- Delivery: CENTURION_DAY #352(A · L3) · #353(B · L2) — 승인 receipt 적용(사용자 위임)
- code PR: CENTURION_DAY#354 머지 `62ae72a5`(→ dev · 12-09 저녁) · stg `62ae72a5`
- Delivery: #355(C) · #357(D) 추가
- 리포트: `research-day-status-fix1.md` · `planner-1-report.md` · `review-doc-1-report.md` · `delivery-1-report.md` · `code-1-{be,fe,app}-report.md` · `review-code-1-report.md` · `code-fix-1-fe-report.md` · `qa-1/qa-1-report.md`(스샷 122)
- 로컬 데이터: 로컬 DB(11442)에 dev 도면 복사(구역 격자 · 방 22 · 룸 타입 5 · 타입-직무 11) — QA 용
- 커밋: `<sha>` — <한 줄>

## 5. 이력 (최신이 위)

- `2026-12-09` researcher 완료 — #6 는 이건학 직원 행 둘(데이터) · #5 는 스펙이 범위를 남김 · #7 은 SSE 통째 교체 + settle 뒤 JS 배치
- `2026-12-09` 사용자 버그 7건 수집 → researcher 발주(dev `4a507d0c` 기준)

이 절은 **재개에 필요한 만큼만** 쓴다. 회고·배운 것은 `SUMMARY.md` 몫이다.
