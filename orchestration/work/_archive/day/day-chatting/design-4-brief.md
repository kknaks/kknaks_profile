# [designer] DAY 고객 문진 웹(/q) — 시안 v4 (v3 피드백 F21 ~ F27)

v1 ~ v3 을 그린 **day `designer` 워커**다. 규칙은 이전 브리프 그대로(로컬 정적 HTML · DAY 디자인 시스템 · 없는 작은 부품은 기존 토큰 · 새 색 0 · 사람/비밀 값 0 · 커밋 금지).
작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-chatting`

⚠ 사용자가 v3 의 메신저 · 「기타」 줄을 보고 크게 화났다(같은 말을 여러 번 했는데 다르게 그림). **이번엔 아래 그림 그대로** 그린다. 해석해서 다르게 만들지 마라.

## 1. 읽을 것

- `orchestration/work/day-chatting/design-feedback.md` 의 **F21 ~ F27** (처리 칸이 계약).
- 기존 부품 모양 원본: 예약 등록 SNS 칸 — `git -C /Users/kknaks/git/CENTURION_DAY show origin/dev:backend/day/templates/partials/reservations_book.html` 76-80줄(`pick(...)` 셀렉트 + 옆 아이디 `input`). **이 모양이 메신저 줄 · 「기타」 줄의 기준이다.**

## 2. 고칠 것

**F21 · F22 메신저** — 한 줄 = 셀렉트 + 입력, 나란히:

```
사용 중인 메신저 (복수 선택 가능)
[ 카카오톡        ▾ ] [ haneul92            ] [×]
[ 라인            ▾ ] [ haneul_k            ] [×]
[ 선택해주세요     ▾ ] [                     ]
```

- 셀렉트 = DAY `day-combo`(예약 등록 `pick` 과 같은 부품). 선택지 = KOS 양식 그대로(없음 · 카카오톡 · 라인 · 위챗 · 왓츠앱).
- 메신저 이름을 글자 칩/라벨로 따로 그리지 않는다. 이름은 **셀렉트 안 값**이다.
- 줄을 채우면 그 밑에 빈 줄 `[선택해주세요 ▾][ ]` 하나가 생긴다. 이미 고른 메신저는 다른 줄 셀렉트에서 고를 수 없다. × = 그 줄 빼기.
- 「없음」 고르면 입력 칸 없이 그 줄만 남고 다른 줄은 지운다.
- 자리 표시 「선택해주세요」 · 다른 언어 Please select · 選択してください · 请选择 · 請選擇 · Silakan pilih.

**F25 「기타」 등 보충 글 선택지** — 선택지 상자와 입력 칸이 **따로, 같은 줄**:

```
[☑ 기타] [ 여드름 흉터                       ]
```

- 입력 칸을 선택지 상자 **안에 넣지 않는다.** 상자 밖 오른쪽 · 기본 입력 칸 모양(`ms-input`). 「기타」 상자 폭 = 글자만큼, 나머지 폭 = 입력.
- 안 고르면 입력 칸 없음. 모든 보충 글 선택지(`isSubText`)가 이 부품.

**F23 · F26 2열** — 선택지 **2개짜리 질문 전부** 2열: 성별 · 방문 유형 · 임신/수유 · 켈로이드 · 지혈 장애 · 통역(그 밖 2개짜리가 있으면 그것도).

**F27** — 「사용 가능한 언어」만 3열(390 · 820).

**F24 패널 빼기** — 질문을 감싸는 카드(테두리 · 바탕 패널)를 **모든 쪽에서** 뺀다. 질문 = 제목 + 선택지, 질문 사이 = 간격(필요하면 얇은 구분선 `--day-border` 계열). 기본 정보 흰/회색 카드도 빼고 필수/선택은 「필수」 배지로만. 동의 묶음도 같게. (선택지 하나하나의 상자는 그대로 둔다 — 빼는 것은 질문을 감싸는 큰 패널.)

나머지(F1 ~ F20)는 v3 그대로 둔다.

## 3. 장면 · 스크린샷

v3 장면 그대로(S0a ~ S7 · S4c · S6c) + **S1e 메신저 3줄(카카오톡 · 라인 채움 + 빈 줄)** · **S3c 건강 「기타」 여러 곳 고름**. 폭 390 · 820. `orchestration/work/day-chatting/design/v4/q-v4-*-{390,820}.png`.

## 4. allowed_paths

- `reference/2026-12-03-day-design/pages/_no-rail/public/questionnaire-v2/` 안
- `orchestration/work/day-chatting/design/v4/`
- 리포트 `orchestration/work/day-chatting/design-4-report.md`

## 5. 검증 — 리포트에 수치로

```
메신저: 줄 = 셀렉트 + 입력(같은 줄) · 이름 칩/라벨 0 · 빈 줄 자동 · 중복 막힘 · × · 없음 (JS 실제 동작)
보충 글: 입력 칸이 선택지 상자 안에 있는 곳 0 · isSubText 수 = 바깥 오른쪽 입력 부품 수
2열 = 선택지 2개 질문 수와 같음 · 언어 3열 · 질문 패널(카드) 0 · 필수 배지 13 그대로
새 색 0 · 외부 0 · JS 예외 0 · git status allowed_paths 만
```

**스크린샷을 장면마다 네가 열어 보고**, 위 ASCII 두 그림과 **같은 모양인지** 눈 확인 표에 적는다. 다르면 고치고 다시 찍는다.

## 6. 완료 보고 — 문구 변경 금지

> 핸들은 dispatch preamble 값을 믿어라.

- 커밋 · push · PR 금지. 끝나면 두 명령 모두:

```bash
orca orchestration send \
  --to term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 --from <네 워커handle> \
  --type worker_done \
  --task-id <taskId — dispatch context> --dispatch-id <dispatchId — dispatch context> \
  --outcome succeeded \
  --subject "designer 완료: 문진 /q 시안 v4" \
  --body "변경 파일 / 반영 요약 / 검증 수치 / 사용자 확인"

orca terminal send --terminal term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 \
  --text "[worker_done] designer 완료 — 문진 /q 시안 v4. 상세는 design-4-report.md" --enter
```

- 막히면: `orca terminal send --terminal term_5d91dc83-f96b-46d1-a61a-2e957823e7f2 --text "[질문] designer(문진 v4): <질문>" --enter`
