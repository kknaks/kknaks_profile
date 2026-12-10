# [designer] DAY 고객 문진 웹(/q) — 시안 v3 (v2 피드백 F15 ~ F20)

너는 v1 · v2 를 그린 **day `designer` 워커**다. 규칙은 v1 · v2 브리프 그대로(로컬 정적 HTML · DAY 디자인 시스템 · 없는 작은 부품은 기존 토큰으로 · 새 색 0 · 문구 짓지 않음 · 사람/비밀 값 0 · 커밋 금지).
작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting`

## 1. 읽을 것

- `orchestration/work/day-chatting/design-feedback.md` — **「v2 피드백」 표 F15 ~ F20 · F18+ · v2-1 ~ v2-3** 가 이번 계약. 처리 칸 그대로 한다.
- v2 리포트 `design-2-report.md` · 화면 `reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/`(이 폴더를 고쳐 쓴다). 양식 원천 `form.json`(KOS DEMO)은 그대로 쓴다.

## 2. 고칠 것

| # | 무엇 |
|---|---|
| F17 | 쪽 = 시작 → 기본 정보 → **시술 정보(원하시는 시술 + 대략적인 시술 예산 한 쪽 · KOS 쪽 제목 · 설명 그대로)** → 건강 정보 → 추가 정보 + 동의 → 끝. 단계 표시 n / 5 |
| F16 · F18 | **모든 질문** 선택지 1열(휴대폰 · 태블릿 둘 다). 격자 없앰 |
| F18+ | **보충 입력 칸은 부품 하나**: 「기타」 등 KOS `isSubText` 선택지를 고르면 **같은 줄 오른쪽**에 한 줄 입력 칸이 붙는다 `[☑ 기타][입력칸]`. 아래로 열리는 칸 · 떨어진 칸 **0**. 건강 · 시술 · 추가 정보 · 메신저 아이디 전부 이 부품. 휴대폰 390 에서 한 줄에 안 들어가면 선택지 글자 칸을 줄이고 입력 칸을 넓힌다(줄바꿈으로 아래로 떨어지지 않게) |
| F15 | 메신저 = **셀렉트(DAY `day-combo`/`pick` 부품 · 선택지 = KOS 양식 그대로 · 「없음」 포함)**. 메신저를 고르면 아래에 `[메신저 이름][아이디 입력칸][×]` 줄이 하나씩 추가(여러 개). 같은 메신저 두 번 안 됨. 「없음」 = 줄 없음(줄이 있으면 지움). 아이디 칸 안내 글 = KOS 보충 글이 있으면 그것 · 없으면 비움 |
| F19 | 건강 질문 8개 전부 **필수** — 「필수」 배지 · 안 고르고 [다음] → 그 카드 빨강(기본 정보와 같은 방식) |
| F20 | 「사용 가능한 언어」 **필수** — 같은 방식([제출] 누를 때) |
| v2-2 | 마지막 쪽 첫 묶음 제목 「추가 정보」 그대로(코디 기본값) |
| v2-3 | 외국어 화면: 달력(연 · 월 · 요일)과 국가번호의 나라 이름 = 브라우저 `Intl.DateTimeFormat` · `Intl.DisplayNames` 로 화면 언어에 맞춰 표시(글자를 짓지 않음). 이메일 칸 이름 = en `Email` · ja `メールアドレス` · zh-Hans `电子邮箱` · zh-Hant `電子郵件` · id `Email`(코디 기본값 · 리포트에 「사용자 확인」 한 줄) |

## 3. 장면 (v2 장면 이름 그대로 · 바뀐 쪽에 맞춰)

S0a · S0b(중국어) · S1a 빈 칸 · S1b 미리 채움 + 메신저 2줄(카카오톡 · 라인) · S1c 달력 · S1d 필수 빠짐 · **S2a 시술 정보(기타 고름 → 오른쪽 입력 칸)** · **S2b 시술 정보 필수 아님 확인용 빈 상태** · **S3a 건강 — 몇 개 고름 + 질환 「기타」 오른쪽 입력** · **S3b 건강 — 안 고르고 [다음] → 빨강** · S4a 추가 정보 + 동의(언어 안 고름 · 필수 동의 안 함) · S4b 모두 고름 · S5 끝 · S6 S1b English(달력 · 국가 이름 영어) · S7 S3a 日本語. 폭 390 · 820.

## 4. allowed_paths

- `reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/` 안
- 스크린샷 `orchestration/work/day-chatting/design/v3/q-v3-*-{390,820}.png`(v1 · v2 그대로 둔다)
- 리포트 `orchestration/work/day-chatting/design-3-report.md`

## 5. 검증 — 리포트에 수치로

```
쪽 수 5(+시작) · 시술+예산 한 쪽 · 모든 질문 1열(격자 클래스 0) ·
보충 입력 칸: isSubText 선택지 수 = 오른쪽 붙은 입력 칸 부품을 쓴 자리 수 · 아래로 열리는 칸 0 (390 · 820 둘 다 눈으로) ·
메신저 = 셀렉트 + 줄 추가 · × · 중복 막힘 · 없음 동작(JS 로 실제 동작) ·
필수 배지 = 기본 4 + 건강 8 + 언어 1 = 13 · 빈 필수 [다음]/[제출] → 빨강 ·
English · 日本語 화면에서 달력 · 나라 이름 한국어 0 ·
새 색 0 · 외부 요청 0 · JS 예외 0 · git status allowed_paths 만
```

**스크린샷을 장면마다 네가 직접 열어 보고** 「눈 확인」 표(잘림 · 겹침 · 아래로 떨어진 입력 칸 · 빈 줄)를 리포트에. 하나라도 걸리면 고치고 다시 찍는다.

## 6. 완료 보고 — 문구 변경 금지

> 핸들은 dispatch preamble 값을 믿어라.

- 커밋 · push · PR 금지. 끝나면 두 명령 모두:

```bash
orca orchestration send \
  --to term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 --from <네 워커handle> \
  --type worker_done \
  --task-id <taskId — dispatch context> --dispatch-id <dispatchId — dispatch context> \
  --outcome succeeded \
  --subject "designer 완료: 문진 /q 시안 v3" \
  --body "변경 파일 / 반영 요약 / 검증 수치 / 사용자 확인"

orca terminal send --terminal term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 \
  --text "[worker_done] designer 완료 — 문진 /q 시안 v3. 상세는 design-3-report.md" --enter
```

- 막히면: `orca terminal send --terminal term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 --text "[질문] designer(문진 v3): <질문>" --enter`
