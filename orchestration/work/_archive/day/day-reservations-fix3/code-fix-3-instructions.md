# [code 고침 3] 추가 수정 E1 ~ E5 · [예약 변경] 세 칸 · SNS — backend · frontend · mobile

같은 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix3`(code 1 + 고침 1 · 2 미커밋 위) · 같은 층 나눔 · 같은 금지(커밋 · push · 다른 층). origin/dev 는 `d855df18` 그대로(rebase 불필요).

## SoT

- **Delivery v2**: `gh issue view 340|341|342 --repo MediSolveAIDev/CENTURION_DAY`(contract v2 · 사용자 재승인 12-08)
- **계약 이름 표 v2**: `delivery-2-report.md` 「BE ↔ 웹 · 앱 계약 이름 표」 — **이 이름 그대로**(같은 폴더)
- SPEC: `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec/products/day/20-spec/` head `f7cc09ce`(007 고침 19 보충 2 · 3 · 000 ⑬ 보충 2 · 003 ㉖ 보충 2 · 008 ⑤ 보충 2)
- 시안: `design/fix3-review.html` 「추가 수정」 탭 · `design/E1-after.html` · `E2-after.html`(두 칸 줄 = 반반 — 기존 DS 클래스로 · 손 style 금지 · 필요하면 day.css 에 규칙)
- 앞 보기 값 이름 `code-1-contract-view.md` 중 통역은 아래로 바뀜

## 바꿀 것 (층별 — 네 층만)

### backend
- migration **0045 고침**(배포 전): `customer.interpreter_language_code` 없애고 **`visit.interpreter_language_code`**(FK · NULL). 0045 upgrade · downgrade · 시험 맞춤.
- 등록: 통역 = 그 방문 칸(처음 값 늘 빈 · RB-11 도 고객 값 안 씀) · 새 고객도 방문에 붙음(attach 경로 — 고객 통역 사본 없앰) · W4 「큐 트랜잭션 고객 통역 저장」 없앰(방문 칸은 등록 흐름).
- **[예약 변경] `PUT …/schedule`** 세 칸 `discharge_at` · `desired_procedure` · `interpreter_language` — **키 없음 = 그대로(옮기기)** · 빈 값 = 비움(통역 · 희망시술) · 통역 · 희망시술 = 서버 검사 통과 시 그 요청 안에서 DAY 바로 저장(400 / 409 = 안 함) · 귀가희망시각 바뀜 = KOS W4 `update-reservation` 최상위 `desiredDischargeDateTimeUtc`(안 바꿈 = 키 없음).
- 008 확정 복사 = 그 방문 통역(값 있을 때만 덮음 · 방문 없으면 attach).
- D5 `save_customer`: 통역 빠짐 · **`sns_type` · `sns_id`**(→ `customer.sns_type` · `sns_account_id` · KOS `snsInfo` · 계정 비면 `snsInfo` 뺌 · 계정만 + 종류 빈 = 400) · 「바뀐 칸만」 정규화 비교 그대로.
- 보기 값: `detail.reservation.interpreter_language{code,name}|None`(고객 쪽 없앰) · 고객 `sns`(`{종류 이름} · {계정}`|None) · 앱 JSON `reservation.interpreterLanguage` · `customer.sns` · `questionnaire.inputAt`(서버 글 · 열린 요청 있으면 문진 행 없어도 `questionnaire` 실음) · 동행 후보 `candidates[].nationality` = 한글 국적 이름(`nation_name` · 표 밖 = 코드).
- **KOS DEMO 실물(완료 조건 · 앞과 같은 조건 — DEMO 지점 · 시험 고객 · 만든 것 취소 · 원래 값 복구 · local 로그인 해제)**: ① `update-reservation` 에 `desiredDischargeDateTimeUtc` 넣어 바꿈 → 다시 읽기 일치 ② **키 없이** 일정만 바꿈 → KOS 기존 귀가희망시각 **유지** ③ 귀가희망시각 비우기 꼴(받는 꼴 그대로 보고) ④ `profile` 에 `snsInfo` 쓰기 → 일치 → 복구.

### frontend
- 상세: 「국적/통역」 → **「국적」** · 예약 정보 **귀가희망시각 아래 「통역」 줄**(「—」) · 「유입채널」 → **「유입 경로」**(쓰는 곳 전부) · 연락처 아래 **「SNS」 줄**(`{종류} · {계정}` · 비면 「미입력」) · 초진 문진 줄 「입력 중 · YYYY.MM.DD HH:MM」(진행 줄에서 「입력 중」 뺌).
- D5 수정 칸: 통역 빠짐 · **SNS 한 줄**(종류 셀렉트 「선택 · 카카오톡 · 라인 · 인스타그램 · 왓츠앱 · 위챗 · 기타」 + 계정 인풋 · form `sns_type` · `sns_id`) · **두 칸 줄(연락처 · SNS · 생년월일/성별) 반반 정렬**(시안 E2).
- 등록 창: 통역 처음 값 = 「통역 불필요」 · dup pick 도 고객 값 안 채움(고침 1 F2 되돌림).
- **[예약 변경] 창**: 귀가희망시각 · 통역 · 희망시술 고칠 수 있게(바꾸기 모드에서 보기 → 칸) · 옮기기(끌어 놓기)는 세 칸 안 보냄.
- 동행 추가 목록 국적 = 서버 한글 이름 그대로.
- 화면 시험 · 문구 근거 표(`test_screen_copy` · `customer_copy`) · verify-day-web 갱신 · architecture 1회.

### mobile
- `reservation.interpreterLanguage` 로 옮김(「예약 정보」 「통역」 줄 · null = 「—」) · 고객 칸 「국적」만 · 「유입 경로」 · `customer.sns` 줄(null = 「미입력」) · `questionnaire.inputAt` 있으면 초진 문진 줄 「입력 중 · …」(앱이 `displays[]` 로 판정 안 함).
- `flutter analyze` · 바꾼 시험 · `build ios --no-codesign` 각 1회.

## 검증 · 보고

각 브리프 §8 — 바꾼 · 새 시험만 1회. 리포트 `code-1-<층>-report.md` 끝에 「## 고침 3」(바꾼 파일 · 계약 v2 대조 · 시험 수치 · 실물(backend)). 완료 = 터미널 주입:
`orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] <층> 고침 3 완료 — <한 줄>" --enter`
