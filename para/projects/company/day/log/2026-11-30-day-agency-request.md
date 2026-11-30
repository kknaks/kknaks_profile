# 작업 요약 — day-agency-request (day)

기간: `2026-11-27` ~ `2026-11-30`
결과: dev 머지 · dev 배포(CENTURION_DAY#305 `7ed17b67` · dev DB 0033) · 스펙 mediness#973 → main `b24430dd` · Delivery #304 닫음 · **prod 는 사용자가 오후에 prod 머지와 migrate-prod 같이**(이 판에 임시 prod 메뉴 = 시술 현황만 포함)

## 1. 무엇을 했나

앞 작업(day-reservation3)에서 링키용 ext 예약 요청 스레드를 열었고, 이번에는 **API 를 직접 붙이지 못하는 외부 에이전시가 같은 요청을 보낼 화면**이 필요했다. DAY 안에 `/agency` 를 새로 두고, 에이전시 테이블 + 계정(에이전시당 하나 · KOS 유입 채널 하나에 연결) · DAY 가 발급하는 OAuth2 불투명 토큰으로 로그인한다. 입구는 새로 만들지 않고 **ext 예약 요청 경로 그대로**이며 인증만 「ext 키 또는 에이전시 토큰」이다. 화면은 요청 현황 · 요청 목록(데려온 손님의 시술 금액 · 취소선 · 엑셀) · 요청 폼(재진 판정 뱃지 · 시간 표)이다. 시안 v1 → v6 → baseline 조사 → SPEC-008 개정(고침 1 ~ 9) → BE/FE → 코드 검수 3회 → 로컬 실물 e2e(KOS 데모 지점) → 사용자 화면 피드백 두 묶음 → dev · prod.

## 2. 적용한 기술·개념

- **같은 계약에 인증만 두 갈래** [[resource-scoped-token]] — ext 예약 요청 8경로를 에이전시가 그대로 쓰게 하고, 의존성 하나가 「ext 키 → 병원」 또는 「에이전시 토큰 → 병원 + 에이전시 + 고정 funnelId」를 돌려준다
  - 왜 이걸 골랐나: 에이전시용 경로를 따로 두면 E1 ~ E8 의 상태 × 행동 · 멱등 · 오류 코드를 두 벌 지켜야 한다. 사용자 「ext 경로 그대로」. 에이전시 토큰은 자기 스레드만 보고, 서버가 funnelId 를 넣고 본문 값은 무시한다(R-10)
  - 무엇이 어려웠나: ext 키 쪽이 에이전시 스레드를 보면 안 된다(E2 ~ E6 남의 것 404) — 한쪽만 막으면 반대편이 샌다. 입구 8개를 전부 시험으로 셌다
  - 근거: `research-1-report.md` R-1 ~ R-14 · `backend/day/routers/api/ext_agency.py` · `review-code-1-report.md`
- **불투명 토큰 + DB 해시 · scrypt · 실패 잠금** — JWT 대신 무작위 토큰을 해시로 저장(끊기 = 행 지우기), 비밀번호는 scrypt, 5회 실패 15분 잠김
  - 왜 이걸 골랐나: 계정이 몇 개 안 되고 서버가 하나라 서명 토큰의 장점(상태 없음)이 필요 없고, 즉시 끊기가 더 중요했다
  - 근거: `backend/day/services/agency_auth.py` · `policies/agency_password.py` · migration `20261128_0033_agency.py`
- **「동일하게」= 같은 코드를 부른다** — 에이전시 시간 표를 병원 예약 현황과 「같게」 만들라는 말을 처음엔 「비슷한 집계」로 받았다가 두 번 어긋났다
  - 왜 이걸 골랐나: 집계를 새로 짜면 줄 경계(운영 시작 분 · 이른 예약으로 늘림) · 회색(`gray_spans`) · 휴식이 매번 조금씩 다르다. 결국 board 의 `row_starts` · `gray_spans` · `reservation_detail.slots` 를 그대로 불러 A4 `rows[].startMin/closed` · `groups[].times` 로 내보내고, 시험에서 board() 결과와 A4 를 직접 대조했다
  - 무엇이 어려웠나: 문서 검수 W3 · W4 가 「줄 경계 · 회색 범위 · 늘림」에서 SPEC 과 코드가 서로 다른 말을 한다는 걸 잡았다 → 결정 「글자 그대로 board 코드」 한 줄로 닫음
  - 근거: `backend/day/policies/agency_day.py` · `queries/reservation_hours.py`(`_seat_visits` 와 같은 거름) · `tests/day/test_agency_day_summary.py` · `review-doc-3/4-report.md`
- **고객 정보 없이 재진 판정** — 이름 + 식별값 하나 조합이 채워지면 판정 조회 1회 → 초진 · 재진 · 여러 명만(고객 정보 0)
  - 왜 이걸 골랐나: `/customers/lookup` 을 열면 외부에 고객 정보가 샌다(사용자). 결과만 돌려주면 폼에서 바로 보여 줄 수 있다
  - 근거: `services/reservation_request_ext.py` `same_customers` · FE `judgeSoon`(300 ms)
- **연락처 = 입력 숫자만 · 표시는 국가별 `-` · 서버가 KOS 꼴로** — 웹 예약 등록 · 고객 등록 · ext E1/E2 · A3 공통 `policies/phone.py`
  - 왜 이걸 골랐나: dev 병원 예약 등록에서 KOS create-visitor 가 앞 0 붙은 번호로 400 — 입구마다 따로 고치지 않고 서버 한 곳에서 바꿈
  - 근거: `backend/day/policies/phone.py` · `tests/day/test_phone_rules.py`

## 3. 막혔던 것 / 사고

- **「예약현황이랑 동일」을 두 번 다르게 지었다** → 첫 판은 그룹 × 1시간 숫자 표(「—」 포함), 사용자 스크린샷 대조로 「왜 시간 테이블이 다르냐」 → 둘째 판도 경계 · 회색이 문서 검수에서 어긋남 → 같은 함수를 부르고 board 대조 시험으로 닫음. 「같게」는 처음부터 「같은 코드 · 대조 시험」으로 받아야 했다
- **셀렉터를 native select 로 지었다** — DAY 에 `day-combo` 가 있는데 FE 가 폼만 보고 기본 select 를 씀 → 사용자 「이 셀렉터가 맞아?」 → 폼 고르기 칸 10개 전부 교체. 브리프에 「DS 부품 grep」을 넣었어야 했다
- **금액 범위를 코디가 잘못 봄** — 환불 처리를 에이전시 페이지 일로 보고 다음 작업으로 나눴다가 사용자 정정(「환불은 여기 책임이 아니잖아」) → 최종 금액만 · 취소선
- **스택 재시작 직후 `Address already in use`** — stop 뒤 바로 start 하면 포트 TIME_WAIT. 다시 start 로 풀림(두 번)
- **dev 까지만인데 prod migration 을 돌려 운영 · dev 사이트가 멈췄다** [[reverse-proxy]] — 사용자 「다 내보낼거야 지금 dev」를 「prod 까지」로 읽고 migrate-prod 를 실행 → 첫 단계 `ensure_edge` 가 바뀐 Caddyfile(앱 사진 경로 100MiB)로 `caddy reload` → admin `/load` 가 열린 SSE 연결이 닫히길 기다리며 멈춤 → 그동안 앞단이 새 요청까지 못 받아 **운영 · dev 둘 다 응답 없음(길게 09:41 ~ 09:52 KST)** → 워크플로 취소 · VM 스크립트 kill · `docker restart day-edge-caddy-1` 로 복구(prod DB 0028 그대로). 배울 것 둘: ① 배포 범위는 「어디까지」를 한 줄로 되물어 확인 ② Caddy reload 는 SSE 가 있는 한 멈출 수 있다 — 오후 prod 전에 Caddy 를 먼저 재시작해 새 설정을 넣어 두면 reload 를 건너뛴다(근본 = vm-deploy.sh reload 시한 · grace_period, 다음 작업)
- **배포 날 임시 조치** — 병원이 prod 에서 시술 현황만 쓰는데 dev 가 메뉴를 다시 열어 둔 상태(65b2de5e) → `APP_ENV=prod` 면 셸 메뉴 = 시술 현황만 · 로그인 뒤 `/board`(스펙 개정 없이 · 다음 날 되돌림). prod 에 ext 키 비밀이 없어 기본 `[]` 라 ext 503 위험이 없음을 VM 에서 키 모양만 보고 확인

## 4. 결정

| 날짜 | 결정 | 왜 |
|---|---|---|
| 2026-11-27 | 에이전시 테이블 + 계정(에이전시당 하나) · DAY 발급 OAuth2 · 입구 = ext 경로 그대로 · 유입 채널 하나 고정 · 관리 화면 없음(DB 직접) | 사용자 |
| 2026-11-27 | 고객 정보 0 · 판정 결과만 | 사용자 「고객 정보는 유출 되면 안되잖아」 |
| 2026-11-28 | 조사 A 묶음 추천대로(불투명 토큰 · scrypt · 자기 스레드만 · funnelId 서버가) | 사용자 「응」 |
| 2026-11-28 | 금액 = 데려온 손님이 받은 시술 금액 · 결제 수단 무관 · 취소선 · 귀속 = 예약 유입 채널 · 날짜 = 내원일 | 사용자 |
| 2026-11-28 | 한도 ext 키 분당 10000 · 에이전시 토큰 분당 500 | 사용자 |
| 2026-11-28 | 연락처 입력 숫자만 · 표시 국가별 `-` · 서버 변환(dev 예약 등록 400 도 같이) | 사용자 |
| 2026-11-28 | ~~지정 원장 · 상담사 칸 둠~~ → 같은 날 뺌(병원이 정함) | 사용자 「직원 목록이 왜 필요한거야」 |
| 2026-11-29 | 시간 표 = 예약 현황과 글자 그대로(row_starts · gray_spans · times) · 폼 고르기 칸 전부 day-combo | 사용자 「예약현황이랑 동일 해야지」 |
| 2026-11-29 | 생년월일 연 · 월 · 일 combo · 판정 = 「고객」 제목 옆 큰 뱃지 | 사용자 「2번이 낫지 않아?」 |
| 2026-11-30 | 임시: prod 셸 메뉴 = 시술 현황만 · 주소 직접 접근은 막지 않음 · 웹만 · 다음 날 되돌림 | 사용자 「임시 조치야 오늘 배포」 |

## 5. 날짜별 로그

- `2026-11-27` 시안 v1 → v3 · 인증 · 계정 · 판정 결정
- `2026-11-28` 시안 v4 → v6 확정 · baseline 조사 · SPEC-008 개정(고침 1 ~ 5) · Delivery #304 · BE/FE · 코드 검수 1 · 연락처 변환
- `2026-11-29` 로컬 e2e · 사용자 피드백(시간 표 · 셀렉터 · 생년월일 · 뱃지) · 고침 6 ~ 9 · 코드 검수 2 · 3 · check.sh 통과
- `2026-11-30` 임시 prod 메뉴 · CENTURION_DAY#305 dev 배포 · prod migration 잘못 실행 → Caddy reload 멈춤 · 복구 · dev 에이전시 계정(본사_전략기획) · 시험 요청 3 · 스펙 #973 머지 · 마감

## 6. 산출물

프로젝트와 당시 작업 문서는 `sync-work-links.py`가 만드는 작업 목차로 연결한다.
아래에는 판단의 근거가 된 리포트·PR·커밋을 구체적으로 남긴다.

- spec PR: https://github.com/MediSolveAIDev/mediness/pull/973 (main `b24430dd`)
- code PR: https://github.com/MediSolveAIDev/CENTURION_DAY/pull/305 (dev `7ed17b67`)
- `kknaksss/day-agency-request` → `dev`
  - `cb87222d` feat(agency): 에이전시 예약 요청 페이지 /agency · 에이전시 계정 OAuth2 · 시간 표 = 예약 현황 기준 · 재진 판정 · 임시 prod 메뉴 (#304)
- 리포트: `research-1-report.md` · `review-doc-1..4-report.md` · `review-code-1..3-report.md` · `be-fix-4/6-report.md` · `agency-design-2..6-report.md` · `e2e-feedback-1.md`

## 7. 잔여

- **prod 배포(사용자 · 오후)** — 순서: Caddy 먼저(VM 에서 Caddyfile 설치 + `docker restart day-edge-caddy-1` · 1 ~ 2초 끊김) → `migrate-prod`(`--ref prod` · sha `7ed17b67c8ef513879872d9cdf3dea4acc5513b5` · prod DB 0028 → 0033) → `git push origin 7ed17b67…:prod`. 그대로 돌리면 오늘처럼 reload 에서 멈출 수 있다
- vm-deploy.sh `caddy reload` 시한 없음 → 멈추면 앞단 전체가 막힘(근본 고침 = 시한 + 재시작 폴백 또는 Caddy `grace_period`)
- dev 데모 에이전시 `hq-strategy`(유입 채널 「본사_전략기획」 · 비밀번호 12자 규칙 건너뛰고 넣음 — 사용자 지정) · 시험 요청 3건(김서연 · 이준호 · 박지민 · KOS 쓰기 없음)
- **임시 prod 메뉴 되돌리기** — grep `임시 — prod 메뉴`(`day/menu.py` · `routers/login.py` · `tests/day/web/test_menu_prod_temp.py` 통째 · `test_login_device.py` 시험 1개) → dev → prod
- prod 에이전시 계정 · 유입 채널 연결 = 병원 승인 뒤 DB 직접(`scripts/seed_agency_account.py`)
- 링키 안내서 고칠 줄: 한도 60 → 10000(§2 · §11) · key 호출자 funnelId 필수 · phone 앞 0 / `-` 받음
- Issue #304 되돌리기 절: 「코드 revert 전 에이전시 스레드 0 확인 또는 닫기」
- 질문 남김: 한국(82) 번호 앞 0 뺀 뒤 9 ~ 10자리 서버 검사 · 판정 뱃지 크기 · 「하나 이상 넣어 주세요」 안내 숨김
- W7 A5 전체 로드 = 다음 판 · 원장 상담 희망 체크(ext 형식 변경) = 다음 판 후보

<!-- work-links:start -->
## 작업 기록

- [[orchestration/work/_archive/day/day-agency-request/README|day-agency-request]]
<!-- work-links:end -->
