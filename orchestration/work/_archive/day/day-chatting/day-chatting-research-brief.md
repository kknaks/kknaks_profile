# [researcher] DAY 채팅 웹 확장 · 문진 QR 개편 — 현황 조사(읽기 전용)

너는 **day `researcher` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting`
코드는 **읽기만** — `/Users/kknaks/git/CENTURION_DAY` 에서 `git show origin/dev:<path>` / `git grep ... origin/dev` 로 본다. 기준 sha = **origin/dev `2cc43a30`** (먼저 `git fetch origin dev` 만 하고, checkout · pull 금지).
스펙은 `/Users/kknaks/git/harness_works/mediness-mediness` 에서 `git show origin/main:products/day/...` 로 본다(checkout · pull 금지).

## 1. SSOT — 먼저 읽을 것

- 스펙: `products/day/20-spec/spec-004-internal-chat.md` · `spec-003-mobile-app.md` · `spec-005-notifications.md` · `spec-000-data-model.md`(채팅 · 문진 칸) · `spec-006-reservation-board.md` · `spec-007-reservation-detail.md`(문진 QR 이 어디 적혀 있는지 — 전체 grep 으로 찾아라)
- **디자인 기준판(웹 · 정본)**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/reference/2026-12-03-day-design/` — `README.md` 먼저. 문진 화면 `pages/_no-rail/public/questionnaire*.html` · `pages/status/reservation-board/res-detail-qr.html` · 스크린샷 `_check/questionnaire.png`. 기준판은 dev `d3a54894` 에서 떴다 — 그 뒤 문진 템플릿 · CSS 가 바뀌었는지 `git log d3a54894..2cc43a30 -- <path>` 로 확인.
- 레포 구조 정본: CENTURION_DAY `AGENTS.md`(origin/dev).

기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

사용자가 두 가지를 하려 한다. 이번 조사는 **시안 · 스펙을 만들기 전에 지금 무엇이 있는지**를 표로 세우는 것이다. 결정하지 않는다.

1. **채팅** — 지금 Flutter 앱에만 있다. 웹(Jinja2 + HTMX + 바닐라 JS 셸)에서도 같은 채팅을 하게 하고 싶다.
2. **문진 QR** — 고객이 QR 로 여는 공개 문진 페이지. 사용자가 **필수값과 디자인이 마음에 안 든다**고 했다. 무엇이 왜 필수인지 근거부터 세운다.

## 3. 계약

해당 없음(조사).

## 4. 먼저 읽을 핵심 파일 (CENTURION_DAY origin/dev)

- 앱 채팅: `app/lib/chat/**` (screens/ · chat_api · chat_stream · chat_state) · 스크린샷 `app/store/0.1.0/screenshots/*/03-chat.png` · `app/test/capture/chat_capture_test.dart`
- 채팅 백엔드: `backend/day/routers/api/chat.py` · `chat_attachments.py` · `backend/day/services/chat_*.py` · `models/chat.py` · `policies/chat.py` · `schemas/chat*.py`
- 웹 셸: `backend/day/menu.py`(RAIL · TABS) · `backend/day/templates/` · `static/day.js` · SSE 를 쓰는 곳 전부(grep `sse` · `EventSource` · `text/event-stream`)
- 인증: 앱 토큰 vs 웹 세션 — 채팅 API 가 어느 인증을 받는지
- 문진: `templates/questionnaire.html` · `partials/customer_questionnaire.html` · `routers/api/public_questionnaire.py` · `schemas/public_questionnaire.py` · `policies/questionnaire.py` · `presentation/questionnaire_text.py` · `emr/kos/mapper_questionnaire.py` · `services/questionnaire_kos.py` · `services/emr_questionnaire_sync.py` · 앱 `app/lib/ui/qr_screen.dart`

위 목록은 출발점이다. **채팅 · 문진이 닿는 곳은 grep 으로 전부 세어라** — 목록 밖에 있는 것이 더 중요하다.

## 5. allowed_paths — 이 밖은 건드리지 마라

- 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/orchestration/work/day-chatting/research.md`
- 다른 파일 생성 · 수정 금지. 코드 · 스펙 레포는 git show/grep 으로만 읽는다. 서버 · 스택 · 포트 띄우지 않는다(스크린샷은 기준판 `_check/` 와 앱 store 스크린샷 경로를 **가리키기만**).

## 6. 조사 항목 — research.md 의 절 순서

### A. 채팅

- A1. **앱 채팅 기능 전수표**: 화면 × 기능(방 목록 · 1:1/그룹 생성 · 메시지 · 읽음 · 첨부(사진/동영상/파일) · 전달 · 검색 · 방 정보 · 멤버 · 알림 · 링크(환자/방문 연결 등)). 각 줄 = 앱 파일:줄 · 쓰는 API · 스펙 절.
- A2. **API · 실시간 표**: 채팅 API 엔드포인트 전부(메서드 · 경로 · 인증 방식 · 응답 스키마). 실시간은 무엇으로(SSE/WS/폴링) · 어디서 연결 · 연결 한도(B42 SSE 연결 한도 언급 찾기). 웹이 **그대로 쓸 수 있는 것 / 막히는 것(인증 · CSRF · CORS · 연결 수)** 을 줄마다 표시.
- A3. **웹에서 새로 필요한 것** 목록(근거 붙여서): 웹 세션으로 채팅 API 호출 가능 여부, 웹 알림(브라우저 알림 · 안 읽음 배지), 첨부 업로드 방식, 직원 권한/직무 규칙(policies/chat.py)이 웹에서 그대로인지.
- A4. **SPEC-004 · 003 에서 「앱 전용」으로 묶인 문장** 전부 인용(절 번호).
- A5. **웹 셸에서 채팅 자리 후보**: 기준판 셸(레일 · 헤더 탭 · 오른쪽 패널 · 팝오버)을 보고 넣을 수 있는 자리를 사실로만 나열(레일 새 메뉴 / 오른쪽 패널 탭 / 플로팅 등 — 각 후보가 기준판의 어느 파일 · 클래스를 재사용하는지). 고르지 마라.

### B. 문진 QR

- B1. **흐름**: QR 발급(어디서 · 누가 · 토큰 수명) → `/q`(공개 페이지) → 제출 → DB 저장 → KOS 반영/KOS 문진 읽기 → 화면(고객 차트 문진 파셜 · 예약 상세 QR) 표시. 단계마다 파일:줄.
- B2. **입력 칸 전수표**(이 조사의 핵심): 칸 이름(화면 문구 그대로) · 입력 형식 · **지금 필수 여부(클라이언트/서버 각각)** · 필수 근거 출처(스펙 절 / 코드 policies / KOS 매퍼가 요구 / 근거 없음) · KOS 로 보내는지 · 저장 칸(테이블.칸). 「근거 없음」 은 그대로 「근거 없음」 으로 적는다.
- B3. **KOS 가 실제로 요구하는 것**: 매퍼 · HAR 참고(`/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/INDEX*` 가 있으면 「KOS 경로 → HAR」 먼저)에서 KOS 문진 쓰기/읽기에 필수인 칸.
- B4. **디자인 현황**: 기준판 문진 화면 · QR 화면이 쓰는 클래스 · 컴포넌트(medikit · day.css) 목록, 모바일 폭 대응 여부, 다국어(외국인 고객 · 여권) 처리 현황. 기준판 이후 바뀐 커밋.
- B5. **스펙 흩어짐**: 문진 · QR 이 적힌 스펙 절 전부(파일 · 절 · 한 줄 요약) — 문진 전용 SPEC 이 없으면 「없음」.

### C. 정할 것

조사하다 사용자 결정이 필요한 것을 **질문 목록**으로만(추천 · 결론 쓰지 마라).

## 7. 범위 제약 — 하지 말 것

- 시안 · 스펙 초안 · 개선안 쓰지 마라. 「이렇게 바꾸면 좋다」 금지 — 사실과 근거만.
- 서버 · docker · 포트 · 앱 빌드 금지. dev/prod DB 접속 금지.
- 확인 못 한 것은 「확인 안 됨」.

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 문서 URL). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- B2 표에서 칸 수 = 템플릿 input/select/textarea 수 = 스키마 필드 수가 맞는지 대조 결과를 숫자로 적는다(안 맞으면 차이를 적는다).
- A2 표의 엔드포인트 수 = `routers/api/chat*.py` 라우트 데코레이터 수 대조 결과를 숫자로.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: 채팅·문진 조사" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
