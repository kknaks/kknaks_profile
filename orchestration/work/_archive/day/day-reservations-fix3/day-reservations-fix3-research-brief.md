# [researcher] 예약 등록 · 예약 현황판 · 예약 상세 · 통역 언어 — 고칠 자리 전수 조사 1

너는 **day `researcher` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/수정`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 이 워크트리는 코디네이터 트리다. **리포트 파일 1개만** 만든다. 다른 파일은 건드리지 마라.
너는 앞 맥락이 없다 — 이 브리프와 §1 문서가 전부다.

## 1. SSOT — 먼저 읽을 것

- **이번 작업 결정표**: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/_RESUME.md` §2 — 사용자와 닫은 결정(R · B · D · T 번호). **이 표가 조사 범위다. 표를 바꾸거나 새 결정을 하지 마라.**
- 코드: `CENTURION_DAY` canonical `/Users/kknaks/git/CENTURION_DAY` 의 **`origin/dev` `ec663a8b`** — checkout · pull 금지. `git -C … show origin/dev:<경로>` · `git grep … origin/dev` 로만 읽는다. 레포 루트 `AGENTS.md` 먼저.
- 스펙: mediness canonical `/Users/kknaks/git/harness_works/mediness-mediness` 의 **`origin/main` `45a2e7e3`** `products/day/20-spec/` — 특히 `spec-000-data-model.md` · `spec-006-reservation-board.md` · `spec-007-reservation-detail.md` · `spec-008-reservation-request.md` · `spec-003-mobile-app.md`. 같은 방식(show)으로만 읽는다.
- 앞 작업 결정(같은 화면): `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/_archive/day/day-reservations-fix2/_RESUME.md` §2(특히 #14 시술만 진행 · #19 문진 정본) · `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/_archive/day/day-reservations-fix/_RESUME.md`(6개월 문진 F4)
- KOS 요청 실물: `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/` — `INDEX` 가 있으면 먼저 본다. 읽기만.

**기대는 개념**: 해당 없음(조사 판).

## 2. 배경 / 무엇을 바꾸나

2026-12-08 사용자 dev 실사용 피드백으로 예약 등록 모달 · 예약 현황판 · 예약 상세 모달(상태별) · 고객 통역 언어를 고친다. 결정은 `_RESUME.md` §2 표에 닫혀 있다. 다음 단계는 **시안(designer) → 사용자 승인 → SPEC → 코드**다. 이 조사는 그 앞에서 **각 결정이 코드 · 스펙의 어디에 닿는지 전부**, 그리고 **결정표가 가정한 사실이 맞는지**를 확인한다.

## 3. 계약

해당 없음(조사 판).

## 4. 질문 — 각 줄에 답 + 근거(파일:줄 · git ref) · 못 찾으면 「확인 안 됨」

목록이 아니라 **전수**다. 「고칠 곳 N개」는 grep 으로 쓰는 곳 전부를 세서 낸다(웹 템플릿 · day.js · 서버 · Flutter 앱 `app/` · /agency · 테스트 · 스펙).

- **Q1 (R1 예약 시간)**: 예약 등록 「예약 시간」 콤보 목록을 만드는 곳(웹 · 앱). 예약그룹마다 시간 단위 값이 DB · KOS 어디에 있나(칸 이름). 지금 지난 시각을 빼는 곳이 있나. 「14:00 - 14:30」 구간 글자를 만드는 곳 전수.
- **Q2 (R3 희망시술 · 귀가희망시각)**: 예약 등록 폼 → 서버 → DB · KOS 쓰기 경로. DAY 예약(방문) 테이블에 비슷한 칸이 이미 있나. 대행사 예약 요청(`reservation_request`)의 비슷한 칸(희망 시술 · 통역 등)과 이름 · 타입. KOS 예약 쓰기 body 에 담을 칸이 정말 없는지(HAR 근거).
- **Q3 (B1 지난 시간 예약)**: 현황판 [+] 를 지난 시간에 막는 곳(웹 · 앱 · 서버 검증 · 스펙 문장) 전수. KOS 가 과거 시각 예약을 받는지 HAR · 코드 근거(실물 쓰기 금지 — 근거 없으면 「확인 안 됨」). 지난 날짜도 같은 막힘인지.
- **Q4 (B2 카드 메뉴)**: 카드 우클릭 메뉴 · 「동행 추가」 팝오버를 그리는 템플릿 · day.js 위치. 메뉴의 [예약 변경] · [예약 취소]가 회색인 이유(꺼짐인지 · 글자 색인지 · 어떤 조건인지).
- **Q5 (D1 예약 상태 바닥 버튼)**: 예약 상태 상세 바닥의 [상담사 선택] · [관리실 선택]이 [접수] 때 같이 보내는 쓰기 체인(KOS op 순서). 예약 상태에서 빼면 바뀌는 서버 · 테스트 · 스펙 문장. 접수 상태 바닥에 같은 버튼이 이미 있는지(있다고 봄 — 확인).
- **Q6 (R2 · D3 「지정원장」)**: 「의사 지정」 · 「지정 의사」 · 「지정의」 · 「담당의」 등 같은 뜻 글자 전수(웹 · 앱 · /agency · 이전 방문 카드 · 스펙 · 테스트 기대값).
- **Q7 (D4 문진 QR · 여권 스캔)**: 두 버튼 표시 조건 코드(`policies/reservation_detail.py` 등). **재진 · 6개월 경과 고객에게 지금 [문진 QR]이 뜨는가.** 앱 대응 화면도.
- **Q8 (D5 고객 정보 수정)**: `services/customer_personal.py` 가 보낼 수 있는 칸 전부 · 웹 진입점 유무 · 쓰는 화면(고객 차트 등). 성명(여권)을 고치면 신분확인 · 여권 스캔 기록에 닿는 곳. 국가번호 · `phoneFormat` 부품 위치.
- **Q9 (D6 제출 시각)**: 「제출됨 · HH:MM」 · 「고객이 입력 중 · HH:MM」 글자를 만드는 곳 전수(웹 · 앱 · 테스트 기대값 · 스펙 문장).
- **Q10 (T 통역 언어)**: 지금 있는 언어 코드 셋 전부 — `reservation_request.interpreter_language` 값 · 통역 기능 `APP_LANGS` · 직원 `interpreting_languages`(`StaffLanguage`) · 문진 언어. 영어 · 일본어 · 중국어 · 광둥어에 맞는 코드가 어떻게 쓰이나. 고객 모델(`models/`) 구조와 마지막 alembic head. 「통역필요」를 추정해 그리는 곳 전수(`reservations_detail.html:130` 외 · 앱 포함). 고객 차트 · 고객 목록에도 통역 표시가 있나.
- **Q11 (스펙 영향)**: 위 결정 각각이 바꾸는 스펙 문서 · 절 목록(spec-000 · 006 · 007 · 008 · 003 …).
- **Q12 (12-08 이후 변경)**: day-room-settings(#336 · dev 배포)가 예약 상세 바닥 · 관리실 선택 · 고객 탭을 바꿨다. 기준판 시안(`reference/2026-12-03-day-design` = dev `d3a54894`)과 지금 `origin/dev` 의 예약 상세 · 예약 등록 템플릿 차이 요약(디자이너가 어느 판을 기준으로 그려야 하나 판단 재료).

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 브리프가 지정한 리포트 파일 1개만 생성)`
- 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/research-1-report.md`

## 6. 구현 단계

1. 역할 문서 · §1 결정표 읽기
2. Q1 ~ Q12 를 코드 · 스펙 · HAR 로 확인
3. 리포트 작성: 질문별 「답 / 근거 / 고칠 자리 전수(파일:줄) / 결정표와 어긋나는 사실」 + 끝에 **「정할 것」**(결정표로 못 닫는 것만 · 추천 한 줄씩) + **「결정표 가정이 틀린 곳」**

## 7. 범위 제약 — 하지 말 것

- 코드 · 스펙 · 시안을 고치지 마라. 워크트리 · 브랜치 만들지 마라. canonical checkout · pull 금지.
- KOS · dev 서버에 쓰기 호출 금지. DB 접속 금지(필요하면 「확인 안 됨 — DB 필요」로 적는다).
- 결정하지 마라. 결정표를 뒤집는 근거가 나오면 근거와 함께 「결정표 가정이 틀린 곳」에 적는다.

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 문서 URL). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
