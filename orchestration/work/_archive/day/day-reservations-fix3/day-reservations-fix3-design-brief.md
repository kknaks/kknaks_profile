# [designer] 예약 등록 · 예약 현황판 · 예약 상세(상태별) 시안 1 — 기준판 위에 고친 판 · 기존 ↔ 바뀐 것 나란히

너는 **day `designer` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/roles/day/designer/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/수정`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 이 워크트리는 코디네이터 트리다. §5 경로 밖은 건드리지 마라. 너는 앞 맥락이 없다 — 이 브리프와 §1 문서가 전부다.
⚠ **이번 시안은 Claude Design(DesignSync) 이 아니다.** 기준판 정적 HTML 을 복사해 로컬에서 고친다. 역할 문서의 DesignSync 절차는 건너뛴다.

## 1. SSOT — 먼저 읽을 것

- **결정표**: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/_RESUME.md` §2 — R · B · D · T 표 + 「조사 뒤 최종 판단」 행. **여기 없는 건 그리지 마라.**
- **조사 리포트**: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/research-1-report.md` — 특히 §0 · §12(기준판 ↔ dev 차이) · §13(정할 것 = 추천값으로 닫힘) · §14
- **기준판(모양 정본)**: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/reference/2026-12-03-day-design/` — `README.md` 먼저 · 화면 `pages/status/reservation-board/*.html` · 에셋 `assets/`(medikit.css · day.css · day.js). **이 셸 · 클래스 · 부품만 쓴다.**
- **12-08 dev 변경**(기준판에 없음): 코드 `/Users/kknaks/git/CENTURION_DAY` `origin/dev` `ec663a8b` — `git -C … show origin/dev:backend/day/templates/partials/room_picker.html` · `…/reservations_detail.html`(checkout · pull 금지). 예약 상세 바닥 [관리실 ▴] 목록 = `room_picker` 꼴 · 오른쪽 「수납 요청」 조각은 dev 에서 없어짐 → **이 둘은 dev 꼴로** 그린다.

**기대는 개념**: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

사용자 12-08 dev 실사용 피드백으로 예약 등록 · 현황판 · 예약 상세를 고친다. 결정은 닫혔다. 이 시안을 사용자가 승인하면 SPEC → 코드로 간다. 사용자는 **기존과 바뀐 것을 나란히** 보고 판단한다(표면 × 상태를 한 화면에서 비교 — 말로 오가지 않게).

## 3. 계약

해당 없음(시안). 그리는 값의 뜻은 결정표 그대로:
- 통역 = 언어 테이블(영어 · 일본어 · 중국어 · 광둥어) · 비면 통역 불필요 · 표시 「대만 / 영어」 · 비면 국적만. **KOS 「고객 언어」와 다른 칸**(예약 상세에는 통역만 보인다)
- 귀가희망시각 = 시각만(날짜 = 예약일)

## 4. 장면 목록 (표면 × 상태 — 장면마다 「기존」 | 「바뀐 것」 나란히)

| # | 표면 | 기준판 파일 | 장면 · 바뀌는 것 |
|---|---|---|---|
| A1 | 예약 등록 | `res-book-new.html` | R1 예약 시간 = 「14:00」(구간 글자 없음) · R2 「지정원장」 · R3 칸 추가 · 순서 = 그룹 · 유입 · 지정원장 / 귀가희망시각 · 통역필요 / 희망시술(텍스트 에어리어) / 예약 메모 |
| A2 | 예약 등록 | 같음 | 예약 시간 목록 열림(30분 간격 · 시작 시각만) |
| A3 | 예약 등록 | 같음 | 통역필요 셀렉트 열림 — 선택지 = 통역 불필요 · 영어 · 일본어 · 중국어 · 광둥어 |
| B1 | 현황판 | `reservations.html` | **오늘의 지난 시간** 칸 = 배경만 다름 + [+] 가능(호버 장면) · 운영 밖 · 쉬는 시간 · 휴무 회색은 지금 그대로 — 두 배경이 **구분되게** |
| C1 | 카드 메뉴 | `res-ctx.html` · `res-ctx-companion.html` | B2 [동행 추가] 누름 → **같은 메뉴 상자 안** 「‹ 동행 추가」 머리 + 같은 시간 예약 목록(따로 뜨는 팝오버 없음) |
| C2 | 카드 메뉴 | 같음 | 같은 시간 예약 없음(「같은 시간 예약 없음」) |
| D1 | 예약 상세 · 예약 · 초진 | `res-detail-reserved.html` | 바닥 = [접수]만(상담사 · 관리실 선택 없음) · D3 「지정원장」 · D4 [여권 스캔] = 신분확인 줄 오른쪽 · [문진 QR] = 초진 문진 줄 오른쪽 · D5 이름 옆 오른쪽 [고객 정보 수정] · D7 국적/통역 「대만 / 영어」 |
| D2 | 예약 상세 · 예약 · 초진 · **수정 중** | 같음 | D5 — 성명(여권) · 연락처(국가번호 셀렉트 + 번호) · 생년월일/성별 · 국적/통역 = 그 자리 인풋 · 셀렉트 · 신분확인 · 초진 문진 · 건강정보는 글자 그대로 · 머리 자리 [취소] [저장] · **모달 크기 · 줄 높이 · 텍스트 에어리어 크기 = D1 과 픽셀 같게**(두 캡처 겹쳐 비교) |
| D3 | 예약 상세 · 예약 · 재진 · 문진 6개월 안 | 기준판 재진 예약 화면(없으면 D1 을 재진 값으로) | D6 초진 문진 = 「제출됨 · 2026.11.30 14:46」 · 문진 QR 없음 · 통역 비었을 때 = 국적만 |
| D4 | 예약 상세 · 예약 · 재진 · **6개월 경과** | 같음 | [문진 QR] = 초진 문진 줄 오른쪽 |
| D5 | 예약 상세 · 접수 | `res-detail-reception.html` | 바닥 [상담사 선택] [관리실 선택] [상담 대기] 그대로 — 관리실 목록 = dev `room_picker` 꼴 · D3 · D5 · D6 · D7 적용 |
| D6 | 예약 상세 · 귀가 완료 | `res-detail-completed.html`(또는 귀가 장면) | D3 · D5 · D6 · D7 적용(모든 상태에 [고객 정보 수정] 보임) |
| D7 | 진행 줄 | 문진 「입력 중」이 보이는 기준판 화면(`res-detail-qr.html` 등) | 「고객이 입력 중 · 2026.12.08 14:46」 날짜 + 시각 |

- 앱(Flutter)은 기준판에 없다 — 이번 시안 범위 밖. 리포트에 「앱 = 웹과 같은 꼴로 SPEC 에서」 한 줄.
- 현황판 카드의 「담당의」는 바꾸지 않는다(범위 밖).

## 5. allowed_paths — 이 밖은 건드리지 마라

- `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/design/` — 시안 · 캡처 전부 여기
- 리포트 1개: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/design-1-report.md`
- 기준판(`reference/`)은 **읽기만**. 고치지 마라.

## 6. 구현 단계

1. 결정표 · 리포트 · 기준판 README 읽기
2. 장면마다 기준판 HTML 을 `design/` 로 복사해 고친다 — 에셋은 복사하지 말고 기준판 `assets/` 를 **상대 경로로** 가리킨다(`../../../../reference/2026-12-03-day-design/assets/…`)
3. 비교 페이지 `design/reservations-fix3.html` 한 장: 위에 표면 탭(예약 등록 · 현황판 · 카드 메뉴 · 예약 상세 · 진행 줄) · 탭 안에 장면별 「기존 | 바뀐 것」 나란히(iframe 또는 캡처) · 장면 이름 = §4 번호. 이 페이지만 비교용 틀 CSS 를 써도 된다(장면 안은 기준판 부품만)
4. 헤드리스로 장면마다 1440 캡처 → `design/shots/<번호>-before.png` · `<번호>-after.png` · D1 · D2 크기 비교 결과(px) 리포트에
5. 리포트 작성(역할 `rules.md` 형식 — Claude Design 절 대신 「로컬 파일 목록」)

## 7. 범위 제약 — 하지 말 것

- 결정표에 없는 칸 · 버튼 · 문구를 넣지 마라. 근거 없는 글자가 꼭 필요하면 비우고 리포트 「사용자 확인」에.
- 새 CSS 클래스 · 손 스타일을 장면 안에 쓰지 마라(지난 시간 배경 등 기존에 없는 꼴이 꼭 필요하면 기존 토큰 변수로만 · 리포트에 그 줄 전부 적기).
- 아티팩트 발행 금지(코디가 렌더를 보고 올린다). 코드 · 스펙 · 기준판 수정 금지. 커밋 금지.

## 8. 검증

```
§4 장면 전부 있음(번호 표) · 장면 안 = 기준판 클래스만(새 클래스 · style 속성 grep 결과 첨부) · 가짜 값만 · D1 ↔ D2 모달 · 줄 · 텍스트 에어리어 크기 같음(px) · 캡처 장면마다 2장 · 기준판 무수정(git status)
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.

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
  --subject "designer 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 \
  --text "[worker_done] designer 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[질문] designer: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
