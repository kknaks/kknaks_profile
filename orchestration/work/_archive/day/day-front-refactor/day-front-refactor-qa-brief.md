
# [qa] DAY 프론트 리팩토링 — 로컬 스택에서 전 화면 실물 확인(로그인 → 화면마다 동작 · 콘솔 오류 0 → 로그아웃)

너는 **day `qa` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/roles/day/qa/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor`
base 브랜치: `origin/dev` → 최종 PR 대상 `dev` (PR 은 코디네이터가 올린다)

**너는 앞 맥락이 없다.** 이 브리프와 「읽을 것」이 전부다. 로컬 스택은 **코디가 이미 띄워 놨다** — 시작 · 멈춤 · 재시작하지 마라. 코드 · 문서를 고치지 마라.

## 1. SSOT — 먼저 읽을 것

- 역할 문서(위) · 워크트리 루트 `AGENTS.md`(「웹 화면」 절).
- 무엇이 바뀌었나(절대경로 · 읽기만): `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/fe-stage4-report.md` 의 맨 위 「허용한 동작 차이」 · 「모듈 표」 · 「차이 목록」(setter 17 · rename 19줄이 어느 모듈인지) — 10분 안에 훑는다.
- 화면 · 모듈 대응: `backend/day/js/names.js`(모듈 목록 = 실행 순서) · `backend/day/static/day.js` 머리 문서 주석(`data-*` 속성별 동작 안내 62줄 — **이것이 시나리오의 재료다**).

**기대는 개념** — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

DAY 웹의 통짜 `day.js`(13,591줄) · `app.css`(12,397줄)를 ES 모듈 37개 · CSS 17파일로 나눴다(PR #369 · 아직 dev 에 안 들어감). **화면 동작은 바뀌지 않아야 한다.** 자동 검사(파이썬 4,416 · JS 285 · 생성물 글자 대조)는 전부 통과했다.
자동 검사가 못 보는 것 = **브라우저에서 실제로 돌 때**다: 다른 모듈의 이름을 못 찾아 나는 `ReferenceError` · setter 로 바꾼 대입(예약 현황 · 예약 상세 · 끌어서 순서)이 실제로 듣는지 · 리스너 등록 순서에 기대는 동작(팝오버 닫기 · 차트 모달의 미저장 닫기 경고 · 뒤로 가기) · CSS 가 빠진 화면.
너는 로그인해서 **모든 화면을 열고 핸들러가 달린 조작을 최대한 많이 눌러 보며 콘솔 오류 · 페이지 오류가 0 인지**, 화면이 깨지지 않았는지 본다.

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

- 로컬 스택 `http://127.0.0.1:11040`(코디가 띄움 · 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-front-refactor` 의 커밋 `d307a2c9` 코드 · `--kos-demo --scheduler` · KOS DEMO 지점 연결 · 로그 `.run/api.log` · `.run/worker.log` 읽기만).
- 로그인 = 그 워크트리 `deploy/kos-demo.env` · `deploy/local.env` 의 데모 지점 계정(값을 출력하거나 리포트 · 스크린샷 · 메시지에 옮기지 마라. 로그인 화면 스크린샷은 입력 전 상태만).
- 브라우저 = Playwright headless Chromium(데스크톱 폭 1440 · 필요하면 태블릿 폭 1024 로 한 번 더 핵심 화면만). `page.on("console")` 의 error · `pageerror` · 실패한 요청(4xx/5xx — 의도한 것 제외)을 **화면별로 전부 모은다.**
- ⚠ 로컬 스택은 dev 서버와 **같은 KOS DEMO 지점 · 같은 시스템 계정**을 쓴다. 오래 끌지 마라 — 목표 40분. 끝나면 **반드시 로그아웃**하고 바로 보고한다(코디가 스택을 내린다).
- ⚠ **KOS 에 쓰지 않는다.** 저장 · 등록 · 삭제 · 호출 · 예약 변경 확정 · 수납 · 상태 바꾸기 버튼을 **누르지 않는다**(누르면 dev 가 보는 데모 지점 데이터가 바뀐다). 여는 것 · 고르는 것 · 입력하는 것 · 취소하는 것 · 닫는 것까지만. 「이건 쓰기인가」 헷갈리면 누르지 말고 리포트에 「안 눌렀다」로 적는다.
  예외로 눌러도 되는 것: 화면 안에서만 도는 것(탭 · 필터 · 정렬 미리보기 · 접기 · 검색 · 날짜 넘기기 · 달력 · 팝오버 · 모달 열기/닫기 · 차트 모달에 글자를 넣고 **저장하지 않고 닫기**(미저장 경고가 뜨는지) · 끌기 시작했다가 제자리에 놓기/Esc).

## 4. 먼저 읽을 핵심 파일

- `backend/day/static/day.js` 1~62줄(속성 안내) · `backend/day/js/names.js`
- `backend/day/templates/*.html`(화면 목록: login · board · reservations · customers · customer_chart · customer_registration · staff_settings · room_settings · hospital_board · questionnaire · agency · forbidden)
- `backend/day/main.py`(화면 라우터 목록 — 주소를 여기서 찾는다)

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 레포 파일 수정 금지 · 브리프가 e2e 테스트 파일을 맡기면 그것만) · 리포트 1개 · 스크린샷 폴더`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/qa-1-report.md`
- 스크린샷: `/Users/kknaks/orca/workspaces/kknaks_profile/clownfish/orchestration/work/day-front-refactor/qa-1/`(시나리오 번호 이름 · 환자 이름 · 전화번호가 크게 찍히는 화면은 피하거나 가린다 — 데모 지점이라 가짜 데이터지만 원칙대로)
- Playwright 스크립트는 네 scratchpad 에(레포에 두지 않는다).

## 6. 구현 단계 — 시나리오

0. `curl http://127.0.0.1:11040/health/ready` · `/login` 200 확인. 생성물이 이 브랜치 것인지: `/static/day.js` 첫 줄에 `source-sha256` · `output-sha256` 이 있다.
   데이터가 들어왔는지(예약 · 환자) 먼저 본다 — 예약 현황이 비어 있으면 동기화를 2~3분 기다려 보고, 그래도 비면 `[질문]`.
1. **로그인 전 화면**: `/login`(렌더 · 입력 · 잘못된 비밀번호 한 번 → 오류 문구가 지금처럼 나오는가) · `/agency`(로그인 폼 렌더 · 입력 · 팝오버/콤보가 있으면 열고 닫기 — 로그인은 하지 않는다) · 문진 `/q/<아무 토큰>`(없는 토큰이면 지금처럼 안내 화면) · 약관류 공개 페이지가 있으면.
2. **로그인** → 첫 화면.
3. **시술 현황판**(board): 탭 전환(←→ 키 포함) · 카드 고르기/다시 눌러 풀기 · 찾기(검색어 입력 → 표시 → 지우기 X) · 전체 선택/액션 바 · 팝오버(의사 호출 창 · 메뉴) 열기 → 바깥 클릭 · Esc 로 닫기 · 툴팁 · 아코디언 · 메모 펼치기 · **끌어서 순서**(끌기 시작 → Esc 또는 제자리) · 차트 모달 열기 → 탭 이동 → 글자 입력 → ✕(미저장 경고가 뜨는가 → 취소 → 다시 ✕ → 버리고 닫기) · 사진 탭 열기 · 방 옮기기 창 열고 닫기 · SSE 로 판이 다시 받아질 때(1~2분 지켜봄) 고른 카드 · 스크롤 · 탭이 지켜지는가.
4. **예약 현황**(reservations): 날짜 넘기기(이전 · 다음 · 오늘) · 달력 열어 다른 날 · 상태 필터 켜고 끄기 · 좌우 넘김 · 카드 클릭 → 예약 상세 모달(탭 · 섹션 · 닫기) · 우클릭 메뉴 열고 닫기 · 「예약 변경」 옮기기 모드 들어갔다가 Esc · 빈 칸 클릭 → 예약 등록 창(고객 검색 입력 · 콤보 · 전화번호 칸 형식 · 닫기 — **등록하지 않는다**) · 예약 요청 목록/상세 창 열고 닫기 · 원내 현황 측면(있으면) · 현재 시각 선.
5. **고객**(customers · customer_chart · customer_registration): 목록 검색 · 필터(날짜 필드 열고 **폼 밖을 눌러 닫기**) · 고객 차트 열기 → 탭 전부(정보 · 방문 · 수납 · 시술권 · 문진 · 메모 · 사진 · 동의 등 있는 대로) · 모달 안 모달 · 뒤로 가기(브라우저 back)로 모달이 닫히는가 · 고객 등록 창 열기(전화번호 · 생년월일 입력 형식 · 닫기 — 등록하지 않는다).
6. **설정 · 직원**(staff_settings): 목록 · 검색 · 직무/권한 편집기 열기 → 값 바꿈 → **저장하지 않고** 나가기(미저장 확인이 뜨는가) · 근무표 탭이 있으면.
7. **설정 · 시술실 관리**(room_settings): 구역 탭 · 도면 칸 **끌기 시작 → 제자리**(rename 된 `rsDrag` 자리) · 크기 조절 손잡이 · 순서 끌기 · 이름 칸 입력 → 저장 안 하고 나가기(확인 창 = `rsLeaveAction` 자리).
8. **원내 현황**(hospital_board): 구역 · 탭 전환 · 방 칸 스크롤 · 칩 · 1~2분 SSE 갱신 때 스크롤 유지.
9. **공통**: 토스트(조작 오류를 일부러 내기 어렵다면 넘어감) · 권한 없는 주소 → forbidden · 브라우저 새로고침 뒤 상태 · 화면 이동(HTMX boost) 뒤에도 동작이 살아 있는가(다른 화면 갔다 와서 팝오버가 열리는가).
10. **CSS**: 화면마다 스크린샷 1장씩. 눈에 띄게 깨진 것(스타일 없는 요소 · 겹침 · 글꼴 없음)만 본다 — 픽셀 대조는 하지 않는다. 가능하면 같은 화면을 dev 서버의 **로그인 없는 페이지**(`https://day-dev.medisolveai.com/login` · `/agency`)와 나란히 1장씩(로그인 화면만 — dev 에는 로그인하지 않는다).
11. **로그아웃** → `/login` 으로 돌아오는가 · 뒤로 가기로 보호 화면이 안 보이는가.

각 시나리오: 절차 → 기대 → 실제 → PASS/FAIL · 콘솔/페이지 오류 수(0 이어야 함) · 스크린샷 이름. 화면에 그 기능이 없거나 데이터가 없어 못 본 것은 「못 봄(사유)」.
FAIL 은 재현 절차 + 콘솔 원문 + (알 수 있으면) 생성물 `day.js` 줄 → 어느 모듈(`names.js` 순서 · 함수 이름으로 grep)까지.

## 7. 범위 제약 — 하지 말 것

- **KOS 에 쓰지 않는다**(§3). 스택을 시작 · 멈춤 · 재시작하지 않는다. 코드 · 문서 · 설정을 고치지 않는다.
- dev · prod 서버에 로그인하지 않는다(로그인 없는 페이지 GET 만).
- 로컬 DB 는 `SELECT` 만(필요할 때).
- 무거운 것을 병렬로 돌리지 않는다 — 브라우저는 하나 · 탭 하나씩. 이 컴퓨터는 오늘 메모리 17GB 까지 갔다. `pytest` · `node --test` · `check.sh` 를 돌리지 않는다.
- 계정 · 토큰 · 환자 실명 · 전화번호를 리포트 · 메시지에 적지 않는다.
- 40분을 넘길 것 같으면 본 데까지 보고한다(남은 시나리오 목록과 함께).

## 8. 검증

```
시나리오별 PASS/FAIL 표 · 브라우저 실물 스크린샷 · FAIL 재현 절차 · 키/토큰/실명 0
```

- 리포트 맨 위: 한 줄 결론(전 화면 콘솔 오류 N · FAIL N · 못 봄 N) + 화면 × 결과 표.
- 끝에: 「로그아웃 했다(시각)」 한 줄.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_18fe1d70-c899-4706-b269-267df35fb1f1 --from term_aa6b310a-8c39-48a4-a18b-e23159087e3f \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "qa 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 \
  --text "[worker_done] qa 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_18fe1d70-c899-4706-b269-267df35fb1f1 --text "[질문] qa: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
