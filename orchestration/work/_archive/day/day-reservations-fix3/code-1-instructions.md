# [code 1루프] Delivery #340 · #341 · #342 구현 — backend · frontend(웹) · mobile(앱) 공통 지시

너는 이 지시서를 받은 **한 층의 워커**다(브리프 제목의 `[backend]` · `[frontend]` · `[mobile]`). **앞 맥락이 없다.** 이 파일 + 네 브리프 §5 · §8 · §9 만 따른다.

- 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/roles/day/<네 역할>/role.md`(+ 같은 폴더)
- 코드 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix3` — branch `kknaksss/day-reservations-fix3` = `origin/dev` **`d855df18`**(alembic head `0044_prescriptions_checked`). `AGENTS.md` 먼저. **세 워커가 같은 워크트리를 나눠 쓴다** — 네 allowed_paths 밖은 절대 건드리지 마라(backend = `backend/` 중 routers(api 제외) · templates · static · styles 밖 / frontend = 그 화면 자리 + 화면 테스트 / mobile = `app/`). 남의 파일이 바뀌어 보여도 되돌리지 마라.
- **커밋 · push · PR 금지**(코디 몫).

## 1. 계약 · 범위 SoT

- **Delivery Issue 3개 본문** — `gh issue view <n> --repo MediSolveAIDev/CENTURION_DAY`: **#340 A 예약 등록 · 통역 데이터 · #341 B 예약 현황판 · #342 C 예약 상세**. 각 본문의 target_delta · 계약 · acceptance · code surface · non_goals 가 범위다.
- SPEC(계약 원천 = mediness draft PR **#981** `ccc55604`): `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix3-spec/products/day/20-spec/` — spec-007 고침 19(+ 보충 · 고침 1 · 2) · spec-006 개정 ㉑ · spec-000 개정 ⑬ · spec-003 개정 ㉖ · spec-008 개정 ⑤. **SPEC 에 없는 동작 · 화면 글자를 짓지 마라.** OQ 로 열린 것(D77 · D78 · D79 · D81 · D82 · D83 · R52 · A96 · A97)은 Issue 의 기본값대로 · 없으면 손대지 말고 보고.
- **승인 시안(화면 꼴 정본)**: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/design/` — `*-after.html`(장면 A1 ~ D7) · `shots/*-after.png` · `../design-1-report.md`(「고침 2」 고객 칸 28px 줄 · 「고침 3」 상세 두 줄). 웹은 이 꼴 그대로, 앱은 같은 배치 · 글자.
- 근거: 같은 폴더 위 `research-1-report.md`(건별 코드 자리 · 닿는 표면 **전수** — 목록 밖에서 FAIL 이 난다) · `delivery-1-report.md`(계약 이름 고정 표 · migration · 되돌리기)

## 2. 계약 이름(고정 — delivery-1-report 「BE ↔ 웹 · 앱 계약」 그대로)

- **A**: 등록 form `discharge_at`(`HH:MM` · 빈 값 = 안 보냄) · `desired_procedure` · `interpreter_language`(표 `code` · 빈 값 = 불필요) · KOS W3 최상위 `desiredDischargeDateTimeUtc`(UTC ISO · `BANNED_TOP` 은 reserve 만 풂) · DB `interpreter_language`(code PK · name · sort_order · 시드 en 영어 · ja 일본어 · zh 중국어 · yue 광둥어) · `customer.interpreter_language_code`(FK · NULL) · `visit.desired_procedure_note`(text · NULL)
- **B**: 웹 `columns[].past_spans[{start_min, end_min}]` · 앱 `columns[].pastSpans[{startMin, endMin}]` · `gray_spans` / `graySpans` = 닫힘만 · `time_gray_spans` 그대로
- **C**: `GET /reservations/visits/{visit_id}/customer/edit` · `PUT /reservations/visits/{visit_id}/customer` · 앱 JSON `customer.interpreterLanguage{code, name} | null` · `questionnaire.time` = `YYYY.MM.DD HH:MM` · `reservation.desiredDischargeAt` · `reservation.desiredProcedureNote`

backend 가 계약을 바꿔야 하면 멈추고 `[질문]`(웹 · 앱이 같은 이름으로 짓고 있다).

## 3. 순서 (네 층 안에서)

- backend: **A → C → B**. migration **0045** 는 A 에서 backend 가 만든다(head `0044` 다음 · 새 표 + 시드 4 · 고객 FK · 방문 희망시술 칸 · downgrade 포함). C 는 A 칸을 읽는다.
- frontend: **A → C → B**(backend 계약 이름으로 먼저 지어도 된다).
- mobile: **C → B**(A 는 앱 화면 변화 = 「지정원장」 글자 · 통역 표시가 C 에 묶임).
- 한 묶음을 끝내면 `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/code-1-<층>-progress.md` 에 한 줄씩(묶음 · 바꾼 파일 · 테스트 수치) 적고 다음 묶음으로 — 터미널이 죽어도 이어 가게.

## 4. 검증 — **건드린 부분만**

- 네 브리프 §8 verify 그대로, 단 **네가 만들거나 고친 테스트 파일만** 각 1회. 전체 스위트 반복 금지.
- backend: KOS 실물 확인(완료 조건) — **A** = `desiredDischargeDateTimeUtc` 가 붙은 reserve 1회 · **B** = 오늘 몇 시간 전 시각 reserve 1회(OQ-R50 — 거절되면 응답 그대로 보고 · 멈추지 말고 나머지 진행) · **C** = D5 `profile` + `passport` 한 행 1회. KOS **데모 지점**만 · 시험 고객만(새로 만든 예약은 확인 뒤 취소) · 스크립트는 `/private/tmp/day-fix3-be/`. 데모 지점 키 · 계정은 로컬 env 그대로(값을 리포트에 적지 마라). 로컬 KOS 시스템 계정 로그인을 쓰면 **끝날 때 해제**.
- 그 밖 층: 로컬 스택 · 사용자 포트 · 프로세스 금지(전체 e2e 는 코디가 따로).
- 테스트에 새 화면 글자를 지어 넣지 마라(SPEC · 시안 글자만).

## 5. 하지 말 것

지난 날짜 예약 열기 · 공개(open) KOS 경로 새로 · 문구 짓기 · KOS `customer.language` 건드리기(통역과 다른 칸) · 커밋 · push · PR · 배포 · 다른 층 파일.

## 6. 보고

`/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/code-1-<층>-report.md`(`<층>` = be · fe · app) — 묶음별 바꾼 파일 · 계약 준수 · 테스트 수치 · 실물(backend) · 「사용자가 실물에서 만날 자리」 · 미결. 완료 보고 = 브리프 §9 두 명령(subject 「<층> 완료: code 1」).
