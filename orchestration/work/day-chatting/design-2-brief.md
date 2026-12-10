# [designer] DAY 고객 문진 웹(/q) — 시안 v2 (페이지 구성 다시 · 사용자 피드백 14건)

너는 v1 을 그린 **day `designer` 워커**다. 역할 문서 · v1 브리프(`orchestration/work/day-chatting/day-chatting-design-brief.md`)의 규칙은 그대로다 —
로컬 정적 HTML · DAY 디자인 시스템 그대로 · 없는 작은 부품은 기존 토큰으로 만든다 · 새 색 0 · 문구 짓지 않음 · 사람 · 비밀 값 0 · 커밋 금지.

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting`

## 1. 읽을 것 (이게 이번 계약이다)

- **`orchestration/work/day-chatting/design-feedback.md` 전부** — F1 ~ F14 와 맨 아래 「페이지 구성(12-09 확정안)」. 처리 칸에 적힌 대로 한다.
- v1 리포트 `design-1-report.md` · v1 화면 `reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/`.

## 2. 0단계 — 양식 원천부터 (이게 안 되면 그리지 마라)

v1 은 `설문내용.har`(고객 **제출본**)을 써서 고른 선택지만 있었다(방문 유형 「재진」 하나 · 메신저 「카카오톡」 하나 · 약관 1개). 사용자가 「시안을 만들다 말았냐」고 했다. **이번엔 선택지 전체가 있는 양식 원천**으로 그린다.

- 원천 = KOS **DEMO 지점** 공개 읽기 2개: `visitor/open/v1/queries/get-visitor-questionnaire` · `get-questionnaire-agreements`
  (CENTURION_DAY dev `backend/day/emr/kos/identity.py:51-52` · 부르는 법 = 같은 파일 · `client.py`). 값(open API key · tenant · 주소)은 `~/.config/day/` 의 로컬 env 파일에서 읽는다. DEMO 내원객 ID 하나가 필요하면 KOS 읽기로 찾는다.
- **읽기만.** 쓰기 · 제출 · 고객 변경 호출 금지. KOS 로그인(sign-in) 금지(시스템 계정 기기 자리를 먹는다). 서버 · 스택 · 포트 띄우지 않는다(스크립트 한 번 호출).
- 키 · 토큰 · 고객 값을 화면 · 파일 · 리포트에 **출력하지 마라.** 저장은 질문 · 선택지 · `inputType` · `isSubText` · `translsMap` · 쪽 제목 · 약관(`title` · `required` · `type` · 번역)만.
- `form.json` 을 이 원천으로 **바꾼다**(`_source` 에 「KOS DEMO 양식 · 받은 날」).
- 받은 양식의 질문 제목을 v1 HAR 질문 15개와 대조해 리포트에 표로(같음 · DEMO 에만 · HAR 에만). **크게 다르면(예: 시술 · 예산 · 건강 질문이 없음) 그리지 말고 바로 코디에게 질문**한다.
- 막히면(값 없음 · 401 등) 30분 넘게 헤매지 말고 코디에게 질문. **가짜 선택지를 지어 채우지 마라.**

## 3. 그릴 것 — 페이지 구성(확정)

| 쪽 | 내용 |
|---|---|
| 0 시작 | 인사 · 안내 · 화면 언어 — **고객 언어 자동 선택**(F1) |
| 1 기본 정보 | **필수** 이름 · 생년월일 · 성별 · 이메일 / **선택** 국가번호 + 휴대폰 → 그 밑 「사용 중인 메신저」(F6) → 주소 · 상세 주소 / 「방문 유형」(F8) |
| 2 시술 | 원하시는 시술 |
| 3 예산 | 대략적인 시술 예산 |
| 4 건강 | 과거 시술력 · 질환 · 복용 약물 · 알레르기 · 임신/수유 · 켈로이드 · 신체 내 금속장치 · 지혈 장애 |
| 5 언어 · 통역 + 동의 | 묶음마다 **제목을 위에**(F14): 「언어 · 통역」(사용 가능한 언어 · 통역 필요) / 「동의」(KOS 약관 전부 · 모두 동의) → [제출] |
| 6 끝 | 제출됨 |

- 질문 · 선택지 · 약관 글자 = **KOS 양식 그대로**(F13). DAY 는 쪽 나눔 · 순서 · 강제만. KOS 양식 「이메일」 질문은 화면에서 **뺀다**(F5).
- 위 표에 없는 질문이 DEMO 양식에 있으면 빼지 말고 가장 가까운 쪽에 두고 리포트에 적는다.
- 페이지 머리 = 단계 「n / 전체」가 위 쪽 수와 맞게.

부품(이미 있는 DAY 부품을 그대로 · dev `4a507d0c` 에서 읽기 — `git -C /Users/kknaks/git/CENTURION_DAY show origin/dev:<path>`):

- **생년월일**(F2): `partials/reservations_dialogs.html:136-139` `birth_button` · `birth_popover` + `day-res-birth` + `static/day.js:2419~`(「YYYY년 MM월」 → 연도 격자 → 월 → 일). 글 칸 `YYYY.MM.DD`. 정적 시안에서 달력이 열린 장면도 그린다.
- **국가번호**(F3): 예약 등록 연락처 `partials/reservations_book.html:70-73` 의 `pick(...)` 고르기 부품.
- **휴대폰 자동 「-」**(F4): `day.js:3314~` `[data-day-phone-box]` · `data-day-phone` — 숫자만 치면 국가번호별 `-` 가 들어간다. 시안에서 실제로 동작하게.
- **메신저**(F6): 예약 등록 SNS 칸(`reservations_book.html:76-80`) 모양 참고 — 단, 선택지는 KOS 양식 그대로.
- **동의**(F10 · F11): KOS 약관 2개(개인정보 수집 이용 = 필수 · 마케팅 정보 수신 = 선택) · 「모두 동의」 — v1 의 위아래 빈 줄 · 배지 자리 이상함을 다시 그린다.
- 이 부품들은 기준판 assets 에 없을 수 있다(기준판 = 12-03 코드). 필요한 CSS/JS 는 dev 원본에서 가져와 `questionnaire-v2/` 안에만 둔다(출처 줄을 주석으로).

## 4. 장면

| # | 장면 |
|---|---|
| S0a | 시작 — 한국인 고객(한국어 자동) |
| S0b | 시작 — **중국인 고객(简体中文 자동 선택)** — 인사 · 안내 · 버튼 전부 중국어 |
| S1a | 기본 정보 — 빈 칸 |
| S1b | 기본 정보 — 미리 채움 + 휴대폰 숫자 입력 → `-` 들어간 상태 + 메신저 고름 |
| S1c | 기본 정보 — 생년월일 달력 열림 |
| S1d | 기본 정보 — 필수 빠뜨리고 [다음] → 빨강 |
| S2 | 시술 |
| S3 | 예산 |
| S4 | 건강 — 「없음」 배타 · 「기타」 보충 글 열림 |
| S5a | 언어 · 통역 + 동의 — 필수 동의 안 함 → [제출] 꺼짐 |
| S5b | 같은 쪽 — 모두 동의 켬 |
| S6 | 끝 |
| S7 | S1b 를 English 로 |

폭 = 휴대폰 390 · 태블릿 820. **스크린샷을 찍은 뒤 네가 장면마다 직접 열어 보고**, 선택지가 하나뿐인 질문 · 잘린 글자 · 빈 줄 · 겹침이 없는지 확인해 리포트에 「눈 확인」 표로 적는다.

## 5. allowed_paths

- `reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/` 안 (v1 파일 고쳐 쓰기 · 새 파일)
- 스크린샷 `orchestration/work/day-chatting/design/v2/q-v2-*-{390,820}.png` (v1 스크린샷은 그대로 둔다)
- 리포트 `orchestration/work/day-chatting/design-2-report.md`
- 그 밖 수정 금지. CENTURION_DAY · `~/.config/day/` · HAR 은 읽기만.

## 6. 검증

```
0단계: 양식 원천 = KOS DEMO(받은 날) · 질문 대조 표 · 선택지 1개짜리 질문 수(원천 그대로인지) ·
저장 키 목록 · 키/토큰/고객 값 grep 0 · KOS 쓰기 호출 0 · sign-in 0
화면: 장면 13 × 2폭 · 필수 배지 4칸만 · 쪽 수 = 6(+시작) · KOS 「이메일」 질문 화면에 0 ·
휴대폰 자동 - 동작 · 달력 열림 · 새 색 0 · 외부 요청 0 · JS 예외 0 · 눈 확인 표 · git status allowed_paths 만
```

리포트: ① 양식 원천 · 대조 표 ② 피드백 F1~F14 → 어떻게 반영(장면 · 파일) ③ 장면 표 · 스크린샷 ④ 가져온 부품 · 새 부품 · 손 CSS ⑤ 검증 수치 · 눈 확인 ⑥ 사용자 확인(번역 없는 글자 등).

## 7. 완료 보고 — 문구 변경 금지

> 핸들은 dispatch preamble 값을 믿어라.

- 커밋 · push · PR 금지.
- 끝나면 두 명령 모두:

```bash
orca orchestration send \
  --to term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 --from <네 워커handle> \
  --type worker_done \
  --task-id <taskId — dispatch context> --dispatch-id <dispatchId — dispatch context> \
  --outcome succeeded \
  --subject "designer 완료: 문진 /q 시안 v2" \
  --body "변경 파일 / 양식 원천 · 대조 / 반영 요약 / 검증 수치 / 사용자 확인"

orca terminal send --terminal term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 \
  --text "[worker_done] designer 완료 — 문진 /q 시안 v2. 상세는 design-2-report.md" --enter
```

- 막히면: `orca terminal send --terminal term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 --text "[질문] designer(문진 v2): <질문>" --enter`
