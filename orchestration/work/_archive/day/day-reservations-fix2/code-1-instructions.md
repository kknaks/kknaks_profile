# [code 1루프] Delivery #306 ~ #309 구현 — backend · frontend(웹) · mobile(앱) 공통 지시

너는 이 지시서를 받은 **한 층의 워커**다(브리프 제목의 `[backend]` · `[frontend]` · `[mobile]`). **앞 맥락이 없다.** 이 파일 + 네 브리프 §9 만 따른다.

- 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/roles/day/<네 역할>/role.md`(+ 같은 폴더)
- 코드 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2` — branch `kknaksss/day-reservations-fix2` = `origin/dev` **`48f224c3`**(유입 FUNNEL 핫픽스 포함 · 최신). `AGENTS.md` 먼저. **세 워커가 같은 워크트리를 나눠 쓴다** — 네 allowed_paths 밖은 절대 건드리지 마라(backend = `backend/day/` 중 routers(api 제외) · templates · static · styles 밖 / frontend = 그 화면 자리 + 화면 테스트 / mobile = `app/`). 남의 파일이 바뀌어 보여도 되돌리지 마라.
- **커밋 · push · PR 금지**(코디 몫). migration 금지(필요하면 멈추고 `[질문]`).

## 1. 계약 · 범위 SoT

- **Delivery Issue 4개 본문** — `gh issue view <n> --repo MediSolveAIDev/CENTURION_DAY`: **#306 A 현황판 · #307 B 쓰기 흐름 · #308 C 상세 표시 · #309 D 문진 /q**. 각 본문의 target_delta · 계약 · acceptance · code surface(파일:줄) · non_goals 가 범위다.
- SPEC(계약 원천 = mediness PR #974 `0ed48665`): `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec/products/day/20-spec/` — spec-006 개정 ⑰ · spec-007 고침 10(+ 보충 2) · spec-000 개정 ⑥ · spec-002 개정 ㉝ · spec-003 2026-11-30 · spec-008 2026-11-30 보충. **SPEC 에 없는 동작 · 화면 글자를 짓지 마라.**
- 근거: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/` — `research-1-report.md`(건별 코드 자리 · 닿는 표면 **전수** grep — 목록 밖에서 FAIL 이 난다) · `be-probe-1-report.md`(KOS 실물 — 경로 · 키 · 순서 제약) · `delivery-1-report.md`(BE ↔ 웹 · 앱 계약 이름 고정 표)
- 뱃지 모양: 같은 폴더 `d61-customer-chart-badge.png`(고객 차트 「주의/불만」 지금 뱃지 — 그대로 씀)

## 2. 계약 이름(고정 — delivery-1-report 「BE ↔ 웹 · 앱 계약」 그대로)

- A: `rows[] {start_min, end_min, lines}` · `cards[] {lane, line, start_min, end_min}`(앱 camelCase) · `time_gray_spans` · `open_min` — 이름 그대로 · 단위만 30분 · 기본 높이 70 · /agency `rows[].startMin`
- B: 409 `reservation_overlap` · `last_error` = `HTTP 400 InvalidRequestException startDateTime:NotAvailable` 꼴 · op 출처 `room_assign.auto_complete` · 동시 op = 오더 메모 · 방 배정 추가 · `보내는 중…`
- C: `round{used, total, current}`(살아 있는 작업 행 `used` = null) · `previousVisits[]`.`receptionAt` · `procedureDoctors[]` · `skipped[]` · `paid` · `dischargeReason` · `health` = 시술 주의 뱃지 글자(값만) · `actions.passportScan` = 고객 단위
- D: `GET /api/public/questionnaire` → `dialOptions[{code, label}]` · 400 `invalid_request` `field = phone.countryCode` · 메신저 답 `subText`

backend 가 계약을 바꿔야 하면 멈추고 `[질문]`(웹 · 앱이 같은 이름으로 짓고 있다).

## 3. 순서 (네 층 안에서)

**A → D → C → B.** B ⑧ 「일부 성공」 화면이 C ⑮ 스냅샷(Rule 14)을 쓰므로 C 를 먼저. 한 묶음을 끝내면 `work/day-reservations-fix2/code-1-<층>-progress.md` 에 한 줄씩(묶음 · 바꾼 파일 · 테스트 수치) 적고 다음 묶음으로 — 터미널이 죽어도 이어 가게.

## 4. 검증 — **건드린 부분만**(사용자 11-30)

- 네 브리프 §8 verify 그대로, 단 **네가 만들거나 고친 테스트 파일만** 각 1회. 전체 스위트 반복 금지.
- backend: KOS 쓰기가 바뀐 묶음(B · D)은 데모 지점 실물 1회(이미 있는 데모 고객 · 예약 금지 · `be-probe-1-report.md` 시험 고객 사용) — 스크립트는 `/private/tmp/day-code1-be/`. 그 밖 층은 로컬 스택 · 사용자 포트 · 프로세스 금지(전체 e2e 는 코디가 따로).
- 테스트에 새 화면 글자를 지어 넣지 마라(SPEC 글자만).

## 5. 하지 말 것

12(여권 국적) · 공개(open) KOS 경로 새로 · 문구 짓기 · migration · 커밋 · push · PR · 배포 · 다른 층 파일.

## 6. 보고

`work/day-reservations-fix2/code-1-<층>-report.md`(`<층>` = be · fe · app) — 묶음별 바꾼 파일 · 계약 준수 · 테스트 수치 · 실물(backend) · 「사용자가 실물에서 만날 자리」 · 미결. 완료 보고 = 브리프 §9 두 명령(subject 「<층> 완료: code 1」).
