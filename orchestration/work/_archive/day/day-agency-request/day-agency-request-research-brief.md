
# [researcher] 에이전시 예약 요청 페이지 — baseline 조사(읽기만)

너는 **day `researcher` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

코디 워크트리에 탄다 — **읽기만.** 리포트 파일 1개만 만든다. 코드 · 스펙 레포는 체크아웃을 바꾸지 말고 `git show` · `git grep` 으로 **ref 를 읽는다**(canonical 은 사용자 체크아웃 — checkout · pull 금지).

⚠ 너는 맥락이 없다. 이 브리프와 아래 「읽을 것」이 전부다.

## 1. SSOT — 먼저 읽을 것

`W=/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/day-agency-request`

- `$W/_RESUME.md` §2 — **결정 표(이미 정한 것 — 다시 열지 마라)**
- 확정 시안 `$W/design/20261127_에이전시요청_v5.html` + `$W/agency-design-5-report.md` · `agency-design-4-report.md`(⑤ 금액 질문 8 ~ 14) · `agency-design-3-report.md`(⑤ 수납 표시 기본값)
- 링키 ext 안내서 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/reference/2026-11-26-reservation-request/linky-ext-reservation-request-guide.md`
- 앞 작업 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/orchestration/work/_archive/day/day-reservation3/_RESUME.md` §2
- 정산 PoC 결정 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약요청/para/projects/summer-star/agency-settlement/10-decision/decision-001-monthly-sales-list.md`(D-04 · D-06 · D-18 · D-20)
- 코드 = CENTURION_DAY **`origin/dev` @ `7af15621`**(`/Users/kknaks/git/CENTURION_DAY` · alembic head = 0032)
- 스펙 = mediness **`origin/main` @ `9bfccfb2`**(`/Users/kknaks/git/harness_works/mediness-mediness` · `products/day/` — SPEC-008 = `products/day/20-spec/spec-008-reservation-request.md`)

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

외부 에이전시가 링키 ext 와 **같은 요청 형식**으로 병원에 예약 요청을 보내는 DAY 웹 페이지를 만든다. 시안은 확정(v5). 다음은 decision → spec(SPEC-008 개정 또는 새 SPEC) → WP 다. 이 조사는 **그 문서들이 지금 코드 · 스펙 위에 정확히 서도록** 사실을 모으는 것이다. 정하지 않는다 — 「정할 것」으로 모은다.

정해진 것(요약): 에이전시 테이블 새로 · KOS 유입 채널(`funnel`) 하나에 연결 · 에이전시당 계정 하나 · DAY 가 OAuth2 토큰 발급(아이디 · 비밀번호) · 입구 = **ext 경로 그대로 + 인증만 「ext 키 또는 에이전시 토큰」** · 같은 서버 · 같은 도메인 · 에이전시 하나 = 병원 하나 · 데모 계정은 DB 에 직접 넣음(관리 화면 없음) · 재진 판정 조회(초진 / 재진 / 여러 명만 · 고객 정보 0) · 시간 표 = 병원 예약 현황 요약과 같은 집계(숫자) · 요청 목록 = 표 + 받은 시술 · 금액(DAY 수납) — 금액 규칙은 아직.

## 3. 질문 — 각각 답 + 근거(파일:줄 @ sha · 스펙 절)

**인증 · 입구**
- Q1. ext 인증 흐름: `Partner` 의존성(`backend/day/routers/api/ext.py` 근처) · `PartnerGrant` 모델 · 병원 결정 · 호출 한도(429) · `X-Day-Client` 검사 순서. 「ext 키 **또는** 에이전시 토큰」을 붙일 수 있는 자리(함수 · 의존성)와 막히는 곳.
- Q2. DAY 기존 웹 로그인 · 세션 · 토큰 구조(`routers/login.py` · 세션 · CSRF 마이그레이션 0003 등). OAuth2 토큰 발급(아이디 · 비밀번호 → access/refresh)을 새로 둘 때 재사용할 수 있는 부품(비밀번호 해시 · 토큰 서명 · 설정 값)과 없는 것.
- Q3. 에이전시 화면을 어떻게 내줄 수 있나: DAY 웹은 템플릿 · htmx 인데, 결정은 「화면이 ext JSON 을 부른다」. 같은 도메인에서 정적 HTML/JS 를 내주는 선례 · 정적 파일 경로 · CORS/CSRF 설정 · 반응형 CSS 선례가 있는지.

**에이전시 구분 · 유입 채널**
- Q4. `reservation_request.client` 칸: 무엇이 채우나 · E4 목록 · E5 상세가 키 단위로 거르는지 `client` 로 거르는지. 에이전시별로 나누려면 `client` 를 쓸 수 있나, 에이전시 FK 가 새로 필요한가(근거만 · 정하지 마라).
- Q5. `funnel` 테이블(KOS FUNNEL 사본): 모델 · 동기화 경로 · `closed` · `default` 칸 · `funnelId` 를 지금 어디서 검사하나(E8 · 본문 검사). 에이전시 ↔ funnel 하나(유일) 제약에 걸리는 것.

**폼 · 시간 표**
- Q6. 재진 판정 함수: 입력 · 출력 · 부르는 곳. 판정만 따로 불러 「초진 / 재진 / 여러 명」만 돌려줄 수 있는 모양인지(고객 정보가 새지 않게).
- Q7. 예약 현황 요약 집계 `reservation_request_reads.read_day`: #300 ~ #303(1시간 행 등)으로 바뀐 게 있나 · 에이전시용 읽기로 그대로 쓸 수 있나 · 비슷한 ext 경로가 이미 있나(`/availability` · `/reservations/board` 와 다른 점).

**수납 · 금액(요청 목록)**
- Q8. DAY 에 수납 · 결제 · 품목 · 할인 · 환불 · 수납 취소 데이터가 **있나**: 테이블 · 모델 · 동기화(KOS 어느 경로) · 방문(`visit`)과 잇는 칸. 요청 스레드 → 만든 예약 → 방문 → 수납으로 이어지는 길(`reservation_request.visit_id` 등)이 있는지.
- Q9. DAY 스펙 · 코드의 금액 정의(수납 · 미수 · 결제 총액 · 선불카드 · 시술권 차감 · VAT) 위치와 내용. 정산 PoC(D-04 최초 유입 채널 · D-06 결제 시각 월 귀속 · D-18 최종 결제만)와 **겹치는 곳 · 다른 곳**을 표로.
- Q10. 시안 v5 「요청 목록」 칸(실결제 · 수납 합 · 환불 · 취소 · 품목 · 구성 시술 · 할인 줄 · 배지)마다 DAY 데이터로 채울 수 있나 — 칸별 O / 가공 / 없음.

**스펙 · 코드 자리**
- Q11. SPEC-008 의 절 구성과 ext 계약(E1 ~ E8) · 웹 경로가 어디 있나. 에이전시 페이지를 SPEC-008 개정으로 넣을 때와 새 SPEC 으로 둘 때 각각 닿는 절 · 다른 스펙(SPEC-001 로그인 등) — 장단만 · 고르지 마라.
- Q12. 이번 작업이 건드릴 표면 전수: 새 테이블 · 마이그레이션(0033) · 라우터 · 서비스 · 설정 · 템플릿/정적 파일 · 시험 · 문서. `git grep` 으로 센 목록(입구 전부).

## 4. 먼저 읽을 핵심 파일

- `backend/day/routers/api/ext.py` · `ext_reservation_requests.py` · `ext_peer.py`
- `backend/day/services/reservation_request_ext.py` · `reservation_request_reads.py` · `ext_availability.py`
- `backend/day/models/reservation_request.py` · funnel · visit · 수납 관련 모델(찾아라)
- `backend/day/routers/login.py` · `templates/login.html` · `partials/login_card.html`

## 5. allowed_paths — 이 밖은 건드리지 마라

- `orchestration/work/day-agency-request/research-1-report.md` (리포트 1개만 새로)

## 6. 할 일

1. 결정 표 · 시안 · 안내서를 읽는다.
2. Q1 ~ Q12 를 코드 · 스펙 ref 에서 확인한다(`git show origin/dev:…` · `git grep … origin/dev`).
3. 리포트: 질문마다 **답 · 근거(파일:줄 @ sha)** · 확인 못 한 것은 「확인 안 됨」. 끝에 **「정할 것」 목록**(decision 단계에서 사용자 · 코디가 정할 것) — 추천이 있으면 근거와 함께 한 줄.

## 7. 범위 제약 — 하지 말 것

- 정하지 않는다. 설계안 · 스키마 초안을 쓰지 않는다(근거 있는 선택지만).
- 코드 · 스펙 · 다른 파일 수정 금지 · canonical checkout · pull 금지 · 커밋 · push · PR 금지.
- 비밀값 · 키 · 운영 고객 정보를 리포트에 쓰지 마라(profile 레포는 공개). 운영 DB 접속 금지.

## 8. 검증

```
질문 Q1 ~ Q12 마다 답 + 근거(파일:줄 @ 7af15621 · 스펙 절 @ 9bfccfb2). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다 · git status 에 리포트 1개만
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --from term_fcad4b02-14b7-4360-bda0-669a26e70bd3 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: 에이전시 페이지 baseline 조사" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] researcher 완료 — 에이전시 페이지 baseline 조사. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
