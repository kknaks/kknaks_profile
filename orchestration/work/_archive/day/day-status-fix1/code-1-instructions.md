# [code 1루프] Delivery #352 · #353 구현 — backend · frontend(웹) · mobile(앱) 공통 지시

너는 이 지시서를 받은 **한 층의 워커**다(브리프 제목의 `[backend]` · `[frontend]` · `[mobile]`). **앞 맥락이 없다.** 이 파일 + 네 브리프 §5 · §8 · §9 만 따른다.

- 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/roles/day/<네 역할>/role.md`(+ 같은 폴더)
- 코드 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-status-fix1` — branch `kknaksss/day-status-fix1` = `origin/dev` **`4a507d0c`**. `AGENTS.md` 먼저. **세 워커가 같은 워크트리를 나눠 쓴다** — 네 allowed_paths 밖은 절대 건드리지 마라(backend = `backend/` 중 routers(api 제외) · templates · static · styles 밖 / frontend = routers(api 제외) · templates · static · styles + 화면 테스트 / mobile = `app/`). 남의 파일이 바뀌어 보여도 되돌리지 마라.
- **커밋 · push · PR 금지**(코디 몫).

## 1. 계약 · 범위 SoT

- **Delivery Issue 2개 본문** — `gh issue view <n> --repo MediSolveAIDev/CENTURION_DAY`: **#352 A 고객 정보 모달 셋 · 예약 일시 · #353 B 원내 현황 · 시술실 관리**. 각 본문의 target_delta · 계약 · acceptance · code surface · non_goals 가 범위다.
- SPEC(계약 원천 = mediness draft PR **#987**): `/Users/kknaks/orca/workspaces/mediness-mediness/day-status-fix1-spec/products/day/20-spec/` — spec-007 고침 21 · spec-003 개정 ㉗ · spec-000 개정 ⑲ · spec-011 고침 5 · spec-010 개정 ⑥. **SPEC 에 없는 동작 · 화면 글자를 짓지 마라.** OQ 는 SPEC 의 기본값대로 · 없으면 손대지 말고 보고.
- 범위 표: `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/_RESUME.md` §2(A1 ~ A6 · B1 ~ B4 · 검수 WARN 처분 행)
- 근거: 같은 폴더 `research-day-status-fix1.md`(건별 코드 자리 · **닿는 표면 전수 grep** — 목록 밖에서 FAIL 이 난다 · 스스로도 grep 으로 다시 세라) · `delivery-1-report.md`(계약 이름 · 되돌리기) · 사용자 스크린샷 `shots/01 ~ 09.png`

## 2. 층별 몫

- **backend**: A4 서버 — 예약 상세 보기 값 · 수정 값에 `name_pronunciation` · `routers/reservation_customer.py` `CUSTOMER_FIELDS` 허용 칸(이 라우터는 api 밖이지만 **허용 칸 · 서비스 쪽은 backend**, 템플릿은 frontend — 경계가 애매하면 backend 가 `routers/reservation_customer.py` 를 맡는다) · `services/reservation_customer.py` `profile_patch` · 앱 JSON `customer.phoneticName` · B1 배지 = 직무 이름(`policies/hospital_board.py` 붙은 직원 · 방 상세 시술 섹션 원천) · B3 ② 판 번호 · ④ 다른 날짜 신호 구분 값(이벤트 data) · B3 ③ 칸 서명 원천(n분 제외) · B4 사이드 조각 응답(`routers/room_settings.py` 는 frontend 경계 — 서비스 값만) · KOS 실물.
- **frontend**: A1 ~ A6 세 모달 템플릿 · CSS(①②③ 같은 기준 · 1fr 1fr · 들여쓰기) · A2 공용 콤보(`day.js` placePop · `.day-combo__opt` nowrap · 폭 하한) · A5 웹 · B1 템플릿 · B3 ① afterSwap 자리 놓기 · ② 판 비교 · ③ 바뀐 방만 교체 · ④ · B4 R1 · R2(사이드만 · 구역 탭 = 도면 포함 끼운 직후) · 화면 테스트.
- **mobile**: A4 앱 예약 상세 발음 줄 · A5 앱 예약 일시 시작만(SPEC-003 ㉗).
- 계약 이름은 Issue · delivery-1-report 그대로. backend 가 계약을 바꿔야 하면 멈추고 `[질문]`.
- 진행 기록: 한 묶음 끝날 때마다 `/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/code-1-<층>-progress.md` 에 한 줄(묶음 · 바꾼 파일 · 테스트 수치).

## 3. 검증 — **건드린 부분만**

- 네 브리프 §8 verify 그대로, 단 **네가 만들거나 고친 테스트 파일만** 각 1회. 전체 스위트 반복 금지.
- backend KOS 실물(완료 조건): **KOS 데모 지점만** · 시험 고객만 · 발음 쓰기 1회(값) + 지우기 1회(`""` — OQ-D96 · 거절되면 응답 그대로 보고 · 멈추지 말고 진행) · 끝나면 원래 값으로 되돌림. 키 · 계정은 로컬 env 그대로(값을 리포트에 적지 마라). 로컬 KOS 시스템 계정 로그인을 쓰면 **끝날 때 해제**(5기기 공유 — dev 서버가 401 남).
- **로컬 DAY worker(동기화) 를 띄우지 마라** — dev 와 같은 KOS DEMO 를 공유해 dev 상태를 되돌린다. 필요한 건 단발 스크립트로.
- 그 밖 층: 로컬 스택 · 사용자 포트 · 프로세스 금지(전체 e2e 는 QA 가 따로).
- 테스트에 새 화면 글자를 지어 넣지 마라(SPEC 글자만).

## 4. 하지 말 것

이름으로 직원 행 합치기 · 공개(open) KOS 경로 새로 · 문구 짓기 · ext API `end` · 서버 `reservation.end` 빼기 · 고객 차트 국가번호 입력 방식 바꾸기(OQ-D91 범위 밖) · 커밋 · push · PR · 배포 · 다른 층 파일.

## 5. 보고

`/Users/kknaks/orca/workspaces/kknaks_profile/fix-현황/orchestration/work/day-status-fix1/code-1-<층>-report.md`(`<층>` = be · fe · app) — 묶음별 바꾼 파일 · 계약 준수 · 테스트 수치 · 실물(backend) · 「사용자가 실물에서 만날 자리」 · 미결. 완료 보고 = 브리프 §9 두 명령(subject 「<층> 완료: code 1」).
