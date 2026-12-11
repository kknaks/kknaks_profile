# [researcher] DAY dev 픽스 조사 — ① 방 배정 규칙 원래 안 되돌리기 ② 예약 모달 직원 메모

너는 **day `researcher` 워커**다. **너는 앞 맥락이 없다.** 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

너는 코디 워크트리 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix` 에 탄다. **코드는 읽기만** 한다.
- 조사 대상 코드: `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1` (CENTURION_DAY · 브랜치 `kknaksss/day-room-memo-fix1` · base `origin/dev` = `7d00fdd5`) — **수정 금지**
- 레포 루트 `AGENTS.md` 를 먼저 읽어라.

## 1. SSOT — 먼저 읽을 것

- 스펙(mediness, canonical 은 사용자 체크아웃 — **`git show origin/main:<경로>` 로만 읽어라**, checkout · pull 금지): `/Users/kknaks/git/harness_works/mediness-mediness`
  - `products/day/20-spec/spec-000-data-model.md` · `spec-002-procedure-board.md` (규칙 17 · 41 · 점유) · `spec-007-reservation-detail.md` (예약 모달) · 고객 정보 모달 / 직원 메모가 정의된 SPEC(grep 으로 찾아라)
- 앞 작업 기록(읽기만): `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/_archive/day/day-room-hold-stg/_RESUME.md` §2 — 이번에 **되돌릴** 결정들
- 사용자 스크린샷: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/shot-reservation-modal.png`(예약 모달) · `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/shot-staff-memo.png`(직원 메모 블록)

기대는 개념: 해당 없음.

## 2. 배경 / 무엇을 바꾸나

### ① 방 배정 규칙 — 12-05 day-room-hold-stg 이전(원래 안)으로 되돌린다 (사용자 확정)

목표 규칙:

| 상황 | 「방 배정」(KOS 작업) | DAY 방 점유 |
|---|---|---|
| 시술 대기 · 시술 진행 진입 | 「방 배정」 **완료** + 방을 시술 작업으로 옮김 — **갈래 하나**(시술 다 끝났나 판정 없음) | 점유 |
| 시술 완료(DAY [종료] · KOS 완료 둘 다) | **아무것도 안 만든다** | 점유 |
| [점유 이동] | 새 방에 「방 배정」 만듦 — **「방 배정」을 만드는 곳은 여기 하나** | 새 방 점유 |
| 귀가 대기 | 남은 「방 배정」 완료(규칙 17) | **점유**(`ROOM_TAKEN_STEPS` 에 `PROCEDURE_DONE` 되돌림 · 예약 상세 「사용 중」도) |
| 귀가 | — | 풀림 |

걷어낼 것(day-room-hold-stg 에서 들어옴 · prod `639801ef` #329 → dev #330 `b526165c`): 규칙 41 「시술 전부 완료」 갈래 · ⓐ DAY [종료] 이어 쓰기 「방 배정」 만들기 · ⓑ 동기화 회차 만들기(보내기 직전 KOS 재확인 · 오늘 실패 거름 · 시스템 토큰 출처 이름 `ROOM_ASSIGN_ORIGIN_EVENTS` 등) · `board_room_hold` · 관련 시험. 원래 모양 참고 = **prod `03262824`(#329 이전)** — `git -C /Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1 show 03262824:<경로>` 로 비교.
**주의**: #329 에는 stg 배포 워크플로 변경도 같이 들어 있다 — 그건 되돌리지 않는다. 그 뒤 dev 에 쌓인 변경(소켓 쓰기 확인 #347~#350 등)이 같은 파일을 건드렸을 수 있다 — 통째 revert 불가 판단의 근거를 실물로 확인해라.

### ② 예약 모달(예약 현황에서 여는 「예약」 모달) — 왼쪽 「건강정보」 아래에 **직원 메모** 블록

고객 정보 쪽에 이미 있는 직원 메모(목록 · [메모 추가] · 별표 · ⋮ 메뉴 · 작성자/수정자 · 날짜 — `shot-staff-memo.png`)가 예약 모달에서도 바로 추가될 수 있어야 한다. 사용자 예상 = 「기능(API)이 있으니 연결하고 디자인만 잡으면 된다」 — **이 예상이 맞는지 실물로 확인**하는 게 조사 목적이다.

## 3. 계약

해당 없음(조사).

## 4. 조사 질문 — 전부 grep 으로 전수(목록을 주는 게 아니다 · 쓰는 곳을 전부 찾아라)

### ①
1. 「방 배정」을 **만드는 · 완료하는 · 방 옮기는 · 취소하는** 코드 위치 전부(dev `7d00fdd5`) — 표: 위치(파일:줄) · 트리거(DAY 조작 / 동기화 회차 / 소켓 / outbox 연쇄) · 하는 일 · 들어온 작업(#329 이전부터 / day-room-hold-stg / 그 뒤).
2. 점유 판정(`ROOM_TAKEN_STEPS` 등)을 쓰는 곳 전부 — 현황판 · 원내 현황 · 예약 상세 「사용 중」 · 방 선택 · 앱 API 등 표면별.
3. 위 목표 표와 어긋나는 곳 = 걷어낼 것 / 되돌릴 것 목록(파일:줄 · 시험 파일 포함).
4. 「엉킨 지점」 — 한 함수에 원래 규칙과 hold 규칙이 섞인 곳, 뒤 작업이 hold 코드에 기대는 곳(소켓 확인 · outbox 연쇄 결과 이름 · counts 키 등). 걷어낼 때 같이 고쳐야 하는 것.
5. `03262824` 대비 규칙 41 · 17 · 점유 코드 diff 요약 — 원래 모양으로 돌릴 때 기준이 될 함수 목록.
6. migration · DB 칸이 hold 때문에 생긴 게 있나(있으면 되돌릴지 = 「정할 것」).
7. 스펙(SPEC-000 · 002 · 007)에서 되돌려야 할 문장 위치(origin/main 파일:줄).

### ②
8. 직원 메모의 지금 구현: API(경로 · 메서드 · 요청/응답) · 서비스 · 화면 템플릿/부분(HTMX 조각인가 · 공용 부품인가) · JS. 메모가 **고객 단위**인지 방문/예약 단위인지.
9. 직원 메모 블록이 지금 쓰이는 **화면 전부**(고객 정보 모달 · 고객 상세 · 앱 등 grep).
10. 예약 모달의 템플릿/라우터 · 이 모달을 여는 **표면 전부**(예약 현황 · 현황판 카드 · 우클릭 · 원내 현황 등) — 넣으면 어디까지 같이 바뀌나.
11. 예약 모달에서 고객 id 를 알 수 있나 — 예약만 있고 고객이 아직 없는 경우(신규 예약)가 있나 → 그때 메모 블록 상태는 「정할 것」.
12. 결론: 「API 연결 + 화면 배치만」으로 되나 / 백엔드 추가가 필요한가. 필요하면 무엇.

## 5. allowed_paths — 이 밖은 건드리지 마라

- `(read-only — 브리프가 지정한 리포트 파일 1개만 생성)`
- 리포트 파일: `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/research-1-report.md` **하나만**.

## 6. 진행

1. 역할 문서 · `AGENTS.md` 읽기 → 2. 질문 1~12 를 grep 전수로 → 3. 리포트 작성(질문별 답 + 근거 파일:줄 · 확인 못 한 것은 「확인 안 됨」 · 결정은 「정할 것」 목록으로 끝에 모음).

## 7. 범위 제약 — 하지 말 것

- 코드 · 스펙 · 문서 수정 금지. 커밋 · push 금지. 로컬 스택 · 서버 · KOS 호출 금지(코드 읽기만).
- 고칠 방법을 정하지 마라 — 「정할 것」으로 모은다. 목표 규칙 표는 사용자 확정이니 다시 논의하지 마라.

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
  --to term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --from term_f1732b32-bc3b-4a63-9fa4-011585c943fd \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
