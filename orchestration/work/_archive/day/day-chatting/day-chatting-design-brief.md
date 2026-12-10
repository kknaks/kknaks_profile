# [designer] DAY 고객 문진 웹(/q) — 다시 디자인 · 시안 v1

너는 **day `designer` 워커**다. 먼저 역할 문서를 읽어라(절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
  - 역할 문서의 Claude Design / DesignSync 절차는 **이번엔 쓰지 않는다.** 시안 = 기준판 안 **로컬 정적 HTML**. 나머지 규칙(DS 부품만 · 가짜 값 · 문구 지어 넣지 않기 · 커밋 금지)은 그대로.

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting` (코디 워크트리 · PR 은 코디네이터)
⚠ 너는 맥락이 없다. 이 브리프와 「읽을 것」이 전부다.

## 1. 읽을 것

- **조사 리포트**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/orchestration/work/day-chatting/research.md` 의 **B 절 전부**(B1 흐름 · B2 입력 칸 전수표 · B3 KOS 요구 · B4 디자인 현황). 지금 화면이 무엇을 어떤 순서로 묻는지가 여기 있다.
- **DAY 디자인 기준판**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/reference/2026-12-03-day-design/README.md` 먼저 — 에셋(`assets/medikit.css` · `day.css` · `day.js`) · 규칙.
  - 지금 문진 화면: `pages/_no-rail/public/questionnaire.html` · `questionnaire-no-token.html` · 스크린샷 `_check/questionnaire.png`. 기준판엔 첫 화면 · 토큰 없음 2장뿐이다 — 나머지 단계는 지금 코드 `git -C /Users/kknaks/git/CENTURION_DAY show 2cc43a30:backend/day/static/day.js` 의 `startQuestionnaire`(:7552-8235)와 CSS `day.css` `.day-q*`(:8042-8225)로 읽는다.
  - 공개 화면 선례: `pages/_no-rail/public/` 나머지 · `pages/_no-rail/agency/`(로그인 없는 화면 한 장).
- **화면 글자 원천(6개 언어)**: `git -C /Users/kknaks/git/CENTURION_DAY show 2cc43a30:backend/day/presentation/questionnaire_text.py`
- **실제 KOS 양식 문항**: `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/설문내용.har` · `설문전송.har` (INDEX.md 먼저). 여기서 **양식 질문 · 선택지 · 입력 형식(`inputType`) · 약관 글자 · 번역(`translsMap`)만** 뽑아 시안 데이터로 쓴다. **고객 이름 · 연락처 · 생년월일 · 토큰 · 쿠키 등 사람 · 비밀 값은 한 글자도 옮기지 마라.** HAR 에서 선택지 전체를 얻지 못하면 얻은 것만 쓰고 리포트에 적는다.

## 2. 왜 · 무엇을 바꾸나 (사용자 결정 2026-12-09)

사용자: 지금 문진 페이지는 **가독성이 너무 떨어진다** → 페이지 자체를 다시 디자인한다.

**필수 칸 = 이름 · 생년월일 · 성별 · 이메일 4개.** (이메일은 새 칸이다 — 지금 화면 · 스키마에 없다.)
그 밖 기본 정보(국가번호 + 휴대폰 · 주소 · 상세 주소)는 **선택 칸으로 남겨 그린다**(코디 기본값 — 리포트 「사용자 확인」에 한 줄).
단계 순서(언어 · 인사 → 기본 정보 → KOS 양식 쪽 → 동의 → 끝)와 동작 규칙(「없음」 배타 · 보충 글 · 필수 약관 · 국가번호는 휴대폰 있으면 필수)은 지금 그대로 두고 **보이는 모양만** 새로 그린다.

쓰는 곳 = 고객 **휴대폰**(QR 로 염)과 병원 **태블릿**(직원이 띄움). 둘 다 그린다.

먼저 할 일: 지금 화면(기준판 스크린샷 + 코드로 읽은 단계)에서 **가독성을 떨어뜨리는 점을 사실로** 리포트 ① 에 표로 적고(무엇이 · 어디서 · 근거 클래스/값), 시안이 각각을 어떻게 풀었는지 같은 표에 짝지어 적는다.

## 3. 장면

| # | 장면 | 데이터 |
|---|---|---|
| S1 | 시작 — 언어 고르기 · 「{name} 님」 · 안내 · [시작] | 가짜 이름 |
| S2 | 기본 정보 — 빈 칸(미리 채움 없음) · 필수 4 / 선택 구분이 한눈에 | — |
| S3 | 기본 정보 — KOS 미리 채움 있음(이름 · 생년월일 · 성별) · 이메일 비어 있음 | 가짜 |
| S4 | 기본 정보 — 필수 빠뜨리고 [다음] 누른 오류 상태 | 가짜 |
| S5 | 양식 쪽 — 하나 고르기 질문 | HAR 문항 |
| S6 | 양식 쪽 — 여러 개 고르기 + 「없음」 배타 + 보충 글 열린 상태 | HAR 문항 |
| S7 | 양식 쪽 — 글 입력 질문(`INPUT_BOX`) | HAR 문항 |
| S8 | 동의 — 필수 · 선택 약관 · 「모두 동의」 · 필수 안 하면 [제출] 꺼짐 | HAR 약관 |
| S9 | 끝(제출됨) | — |
| S10 | 오류 — 링크 없음/만료 · 불러오기 실패(KOS) | — |
| S11 | S3 를 **English** 로 · S5 를 **日本語** 로 (번역 = 글자 원천 · HAR `translsMap`) | |

폭: **휴대폰 390** 과 **태블릿 세로 820** 두 가지 스크린샷(장면마다). 한 HTML 에서 장면을 JS 로 바꿔도 되고 장면마다 한 장이어도 된다.

## 4. 먼저 읽을 핵심 파일

위 1절과 같다.

## 5. allowed_paths — 이 밖은 건드리지 마라

- 새 폴더 `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/` — `README.md` 한 장 + 화면 HTML + 그 화면 전용 JS/CSS(꼭 필요하면 이 폴더 안에만) + 시안 데이터 JSON(문항 · 약관만)
- 스크린샷: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/orchestration/work/day-chatting/design/q-v2-S*-{390,820}.png`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting/orchestration/work/day-chatting/design-1-report.md`
- **기준판 `assets/` · 다른 `pages/` · `index.html` · `README.md` 수정 금지**(등재는 코디가 한다). CENTURION_DAY · HAR 원본은 읽기만.

## 6. 범위 제약 — 하지 말 것

- **(12-09 추가 · 사용자) DAY 디자인 시스템 그대로 + 없는 작은 부품은 만든다** — 기존 토큰만 · 새 색 0 · `day-q__*`/`day-*` 이름 · questionnaire-v2/ CSS 안에만 · 리포트에 「새로 만든 부품」 표.
- **새 색 · 새 토큰 금지.** 기준판 `medikit.css` · `day.css` 의 변수 · 클래스 · 부품(버튼 · 입력 · 칩 · 라디오/체크 · 진행 막대)만 쓴다. 글자 크기 · 간격 · 배치용 손 CSS 는 허용하되 **목록을 리포트에**(새 색 값 0).
- **화면 문구를 지어 넣지 않는다.** 글자 원천(`questionnaire_text.py` 6개 언어) · HAR 의 KOS 글자 · 이 브리프의 「이메일」만. 새 칸 「이메일」의 ko 외 언어 글자 · 그 밖 꼭 필요한데 없는 글자(선택 표시 · 오류 문장 등)는 넣지 말고 비워 두거나 원천의 기존 글자를 쓰고, 리포트 「사용자 확인」에 목록으로.
- 그리지 않는 것: 직원 화면(예약 상세 [문진 QR] 팝오버 · 앱 QR 화면) · 여권 · 서버 동작 · 저장 흐름.
- 사람 이름은 가짜만. 실명 · 계정 · 토큰 0.
- 커밋 · push · PR 금지. 서버 · 스택 · 포트 띄우지 않는다(정적 파일 + headless 브라우저 스크린샷만).

## 7. (없음)

## 8. 검증

```
S1~S11 전부 있음(표) · 390 · 820 스크린샷 장면마다 · 필수 4칸(이름·생년월일·성별·이메일)만 필수 표시 ·
새 색 0(기준판 css 밖 색 값 grep 결과) · 외부 네트워크 요청 0 · JS 예외 0 ·
HAR 에서 옮긴 값에 사람·비밀 값 0(옮긴 키 목록) · git status 에 allowed_paths 만
```

리포트(`design-1-report.md`): ① 지금 화면 가독성 문제 ↔ 시안 해법 표 ② 화면 파일 · 장면 표 · 스크린샷 ③ 쓴 기준판 부품 · 손 CSS 목록 ④ 검증 수치 ⑤ 사용자 확인(지어야 했던 글자 · 기본값으로 그린 곳).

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
  --subject "designer 완료: 문진 /q 시안 v1" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 \
  --text "[worker_done] designer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 --text "[질문] designer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
