# [designer] 해피콜 시안 7판 — 고객관리 목록에서 고객 이름 누르면 「고객 요약」 팝업 (JS 동작)

너는 **day `designer` 워커**다. **앞 맥락이 없다** — 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall` (코디와 같은 트리 — §5 밖은 건드리지 마라)
**⚠ Claude Design 아님.** 로컬 HTML + JS.

## 1. 먼저 읽을 것

- 대상 화면: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/customer/happycall.html` + `happycall.js` · `happycall.css` · `happycall-data.js` (목록 · 오른쪽 기간 요약 사이드가 JS 로 동작 중 — 깨지 마라)
- **고객 정보 부품 본(그대로 가져다 쓸 것)**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/_no-rail/kit/kit-modal.html` · `kit.html`(`day-cust` · `day-cust__local` · `day-vital` · `day-divider-v` 등 고객 머리 부품) · 고객 차트 화면 `pages/customer/chart-info.html` · `chart-visit.html` · `chart-memo-add.html`(정보 · 방문(시술) 내역 · 메모 칸 모양) · 모달 본 `pages/settings/settings-rooms-edit.html`(`ms-modal day-modal`)
- 원천 칸(코드 dev `1a3741e8` — 이 칸에 있는 값만 그린다): 아래 §3 표

## 2. 배경

해피콜을 거는 직원이 목록에서 고객 이름을 누르면 「연락에 필요한 것」을 한 화면에서 본다. 사용자: 시술 전체 내역 · 직원 메모 · 연락처 · 에이전시로 왔는지 · SNS 로 연락해야 하는지. **특이사항은 빼라**(사용자).

## 3. 팝업 구성 — 이대로 (위에서부터)

```
┌ 고객 요약 모달 (ms-modal day-modal · 폭은 kit-modal 고객 모달과 같게) ───────── × ┐
│ 다카하시 미오 │ 일본          TAKAHASHI MIO                                 │ ← day-cust 머리(이름 │ 국적 · 영문)
│ 여 · 만 32세 · 차트 12345 · 재진                                            │ ← day-vital 줄
├──────────────────────────────────────────────────────────────────────────────┤
│ 연락                                                                          │
│  전화      +81 90-1234-5678   보조 +82 10-…                                   │
│  SNS       LINE · tanaka_ai                                                   │
│  이메일    …                                                                  │
│  언어      일본어 · 통역 일본어(이번 방문)                                      │
│  수신 동의 마케팅 ✓ · 정보성 ✓                                                 │
│  유입      에이전시 「OO 에이전시」  (유입 채널이 에이전시면 에이전시 이름 · 아니면 유입 이름) │
│  담당      원장 OOO · 상담실장 OOO                                             │
├──────────────────────────────────────────────────────────────────────────────┤
│ 직원 메모 (n)          ← 최신 위 · 중요 표시 · 작성자 · 시각 · 3개 넘으면 [더보기]     │
├──────────────────────────────────────────────────────────────────────────────┤
│ 시술 내역 (방문 n)     ← 방문별 묶음: 날짜 · 시술(상품 + 옵션 트리 — 목록 시술명 칸과 같은 모양) │
│                          최신 방문 위 · 이번 해피콜 방문은 강조 · 4방문 넘으면 몸 안 스크롤      │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                     [고객 차트 열기]  [닫기]  │ ← 차트 = chart-visit.html 링크
└──────────────────────────────────────────────────────────────────────────────┘
```

원천(값이 없으면 그 줄은 「—」 · 줄 자체를 빼지 말 것):
| 칸 | 원천 |
|---|---|
| 이름 · 영문 · 국적 · 성별 · 생년월일(만 나이) · 차트번호 · 초진/재진 | `customer.name · passport_surname/given_names · nationality · gender · birth_date · chart_number · is_new` |
| 전화 · 보조 전화 · 이메일 | `customer.phone_country_code + phone_number · additional_phone_* · email` |
| SNS | `customer.sns_type + sns_account_id` · `customer_line_account` |
| 언어 · 통역 | `customer.language` · 방문 `visit.interpreter_language_code` |
| 수신 동의 | `customer.agreed_marketing · agreed_informational` |
| 유입 · 에이전시 | 방문 유입(`visit.funnel_id`) 없으면 고객 유입(`customer.funnel_id`) → `funnel.name` · **그 funnel 이 `agency.funnel_id` 와 같으면 에이전시 이름**(에이전시 하나 = 유입 채널 하나) |
| 담당 | `customer.assigned_doctor_id · assigned_counselor_id` → 직원 이름 |
| 직원 메모 | `customer_memo.body · important · author_staff_id · created_at` |
| 시술 내역 | `visit` + `visit_task`(시술 · 완료) — 상품 + 옵션 |

데이터: `happycall-data.js` 에 고객별 가짜 값 추가(전화 국가번호는 국적에 맞게 · 이름 · 메모 본문은 가짜 · 시술 · 상품 이름은 지금 데이터의 KOS 상품 이름 · 에이전시 고객 2~3명 · LINE/WeChat/KakaoTalk 등 SNS 섞기 · 값 없는 칸도 섞기).

## 4. 동작 · 확인 (headless · 실제 클릭 · 직렬)

- 목록 고객 이름(링크) 누르면 팝업 · × / [닫기] / 바깥 누름 / Esc 닫기 · 사이드 카드의 고객 이름을 눌러도 같은 팝업(선택)
| # | 상태 | 스크린샷 |
|---|---|---|
| R1 | 에이전시 고객 · LINE · 메모 2 · 방문 3 | `design/happycall-7-R1.png` |
| R2 | 한국 고객 · 영문 없음 · SNS 없음 · 메모 0 | `-7-R2.png` |
| R3 | 메모 5(더보기) · 방문 6(스크롤) | `-7-R3.png` |

## 5. allowed_paths

- 고침: `reference/2026-12-03-day-design/pages/customer/happycall.html` · `happycall.js` · `happycall.css` · `happycall-data.js`
- 스크린샷: `orchestration/work/day-happycall/design/happycall-7-*.png`
- 리포트 1개: `orchestration/work/day-happycall/design-7-report.md`
- 그 밖 금지

## 6. 하지 말 것

- 특이사항(`customer_notes`) 넣지 마라 · 주민번호 · 여권번호 넣지 마라
- 문구 지어 넣기 금지 — 화면 글자 = §3 그림 · 표의 글자 + 기존 고객 차트 화면 글자. 새로 쓴 글자는 리포트 「코디 확인」에 전부
- `style=""` 0 · 새로 넣는 JS `.style.` 0 · 새 색 0 · 기존 부품 클래스 우선(kit · chart 화면에 있는 것)
- 목록 · 사이드 기존 동작 깨지 마라

## 8. 검증

```
R1~R3 표 · 쓴 기존 클래스 목록 · 콘솔 에러 0 · grep style 0
```

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_278a1e06-8770-4368-9d62-8e00da47a1df --from term_a0b0ee03-d9ca-4568-b7b2-2bad83d7323e \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "designer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_278a1e06-8770-4368-9d62-8e00da47a1df \
  --text "[worker_done] designer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_278a1e06-8770-4368-9d62-8e00da47a1df --text "[질문] designer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
