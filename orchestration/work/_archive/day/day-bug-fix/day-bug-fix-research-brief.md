# [researcher] DAY dev 피드백 3건 원인·고칠 자리 조사 (read-only)

너는 **day `researcher` 워커**다. **너는 앞 맥락이 하나도 없다.** 아래 「읽을 것」을 먼저 읽어라.

- 역할 문서(절대경로): `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)
- 코드 레포 규약: CENTURION_DAY 루트 `AGENTS.md` (아래 §1 방식으로 `origin/dev` 판을 읽는다)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix` (코디 워크트리 — **리포트 파일 1개 말고는 아무것도 만들거나 고치지 마라**)

## 1. SSOT — 먼저 읽을 것

- **코드 = CENTURION_DAY `origin/dev` @ `62ae72a5`** (#354 머지 뒤 최신).
  canonical `/Users/kknaks/git/CENTURION_DAY` 는 사용자 체크아웃이고 **dev 보다 뒤**(a6aa4ba5)다 — **작업 트리 파일을 읽지 말고**
  `git -C /Users/kknaks/git/CENTURION_DAY show 62ae72a5:<path>` · `git -C … grep <패턴> 62ae72a5 -- <경로>` 로 읽는다. checkout · pull · 워크트리 생성 금지.
- **스펙 = mediness `origin/main` 의 `products/day/`** — `git -C /Users/kknaks/git/harness_works/mediness-mediness show origin/main:products/day/<…>` 로 읽는다(canonical 은 더티 체크아웃 — 손대지 마라).
  수납 · 예약 카드 · 귀가 대기 관련 SPEC 조항을 찾아 근거로 붙인다. 스펙에 없으면 「스펙에 없음」.

**기대는 개념**:

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/para/areas/concept/design/surface-state-matrix.md` — 2번 카드는 「쓰이는 표면 × 상태」 표로 전수 정리한다
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/para/areas/concept/qa/input-space-enumeration.md` — 3번은 증상 하나만 보지 말고 「단계 × 수납 추가 시점 × 시술 완료 경로」 조합 표로 어디서 깨지는지 본다

## 2. 배경 — 사용자 dev 실사용 피드백 3건 (2026-12-10)

**1. 스크롤 끝 바운스로 흰 배경이 보임**
- 웹 예약 현황 스케줄(day-dev.medisolveai.com, 맥 Chrome 으로 보임)에서 아래로 내렸다 위로 올리면 끝에서 테이블 헤더가 튕기고, **페이지 전체가** 튕겨 뒤 흰 배경이 보인다.
- 사용자: 「여기 말고 다른 데도 그럴 것 같다」. 앱(Flutter)에서도 보이는지는 사용자 확인 대기 — 웹 · 앱 둘 다 조사한다.

**2. 예약 카드 배치를 다른 시술 카드와 같게** (UI 변경 — 조사는 「지금 무엇이고 어디를 고치나」까지)
- 지금: `이름(한국 발음)` / `국적` 두 줄.
- 바꿀 모양(사용자 확정):
  ```
  1줄  이름 | 국적                [초진/재진]   ← 길면 「이름」만 말줄임. 국적·뱃지는 항상 보임
  2줄  영어 이름
  3줄  직원(있을 때, 항상 왼쪽)    [수납필요]   ← 수납필요는 생길 때만, 항상 3줄 오른쪽. 직원 없으면 왼쪽 비움
  ```
- 「다른 시술 카드」 = 이미 이 배치를 쓰는 카드 부품. **그 부품이 어디 있는지** 찾아 재사용 가능한지 본다.
- 사용자: 「지금 재진 뱃지도 없는 것 같다」 — 예약 카드가 초진/재진 값을 받는지, 받는데 안 그리는지 확인.

**3. 귀가 대기 단계에서 추가한 수납에 [수납하기] 버튼이 없음** (버그)
- 재현(사용자): 시술 다 끝냄 → **귀가 대기** 단계 → KOS 에서 시술 후 수납 추가(라라필 블랙필, 수납필요) → KOS 에서 해당 시술 **강제 완료** → DAY 귀가 대기 모달에 [수납하기] 없음.
- dev DEMO 환자 **「홍길삼」**(KOS No.573), 2026-12-10 방문. DAY 모달 화면:
  - 상단 「수납되지 않은 금액이 있습니다」 경고는 **뜬다**
  - 그런데 상품 합계 273,900 / **총 수납 금액 0원 · 수납 완료 0 · 수납 필요 0**
  - 시술 목록: 라라필 > 블랙필 두 줄 중 **두 번째 블랙필이 「시술 전」** (KOS 는 취소선 = 완료)
  - 하단 버튼: 처방전 출력 · 관리실·A-룸2 · 귀가 처리 — **수납하기 없음**
- KOS 화면: 「수납이 필요한 시술이 남아 있습니다 · 추가 수납하기」, 수납 1건 273,900 선불카드(10:23:40), 진행할 시술 6줄 전부 취소선, 마지막 블랙필에 「수납필요 라라필」.
- 사용자 기대: **수납필요가 떠 있으면 단계와 상관없이 수납하기가 있어야 한다.**

## 3. 계약

해당 없음 (조사만).

## 4. 먼저 볼 곳 (출발점일 뿐 — 전수는 grep 으로)

- `backend/day/policies/reservation_amounts.py` · `reservation_treatments.py` · `reservations.py` · `reservation_inhouse.py` — 금액 · 시술 상태 · 버튼 판단
- `backend/day/dtos/reservation.py` · `reservation_inhouse.py` · `hospital_board.py`
- `backend/day/models/purchase.py` · `models/task.py` · `enums/purchase.py`
- 웹 템플릿 · static(예약 현황 · 귀가 대기 모달 · 카드), 앱 `app/lib/ui/reservation_table.dart` · `board_rooms.dart` · `room_screen.dart` · `widgets.dart`
- KOS 동기화(소켓 · 폴링 · 스냅샷)에서 수납 · 시술 완료가 들어오는 경로

## 5. allowed_paths

- 리포트 **1개만** 생성: `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/research-day-bug-fix.md`
- 그 밖은 읽기만.

## 6. 할 일

**1번 — 바운스**
1. 웹: 스크롤이 생기는 컨테이너를 **전부** grep 으로 센다(`overflow` · `overscroll-behavior` · `position: sticky` · body/html 높이). 화면(라우트)별 표: 화면 · 스크롤 주체(body/내부 div) · 지금 overscroll 설정 · 바운스 나는지(코드 근거).
2. 흰 배경이 왜 보이는지(html/body 배경 미지정 등) 근거.
3. 앱(Flutter): 스크롤 위젯의 physics(Bouncing/Clamping) 전수 표. 웹뷰가 있으면 그것도.
4. 고칠 자리 후보(공통 한 곳 vs 화면별)와 영향 범위.

**2번 — 예약 카드**
1. 예약 카드가 쓰이는 **표면 전부**(웹 예약 현황 스케줄 · 다른 웹 화면 · 앱)를 grep 으로 세고, 표면 × 상태(직원 유무 · 수납필요 유무 · 초진/재진 · 이름 길이) 표.
2. 「다른 시술 카드」 부품 위치와 지금 배치 · 말줄임 · 뱃지 구현. 예약 카드가 재사용할 수 있는지.
3. 카드에 필요한 값 5개(국적 · 영어 이름 · 담당 직원 · 초진/재진 · 수납필요)가 **지금 예약 카드 데이터에 있는지** — 있으면 필드 경로, 없으면 어디서 가져와야 하는지.
4. 재진 뱃지가 안 보이는 원인.

**3번 — 수납하기 버튼**
1. **원문 먼저**: 홍길삼 12-10 방문의 dev DB 상태(수납 · 구매 · 시술 task 행)를 읽기 전용으로 확인. 서버 접속은 `ssh day-vm` / DB 는 `day-db` 터널(15432), 비밀값은 `~/.config/day/` — 리포트에 값 적지 마라. **SELECT 만**, rules.md 대로 컬럼 · enum 먼저.
2. DAY 가 KOS 에서 받은 원문(저장된 스냅샷 · 동기화 로그 · 서버 로그)에 추가 수납(라라필 블랙필) · 강제 완료가 들어왔는지. **KOS 에 새로 로그인하지 마라**(시스템 계정 5기기 공유 — 로컬 로그인은 dev 서버를 401 로 만든다). 원문이 DAY 쪽에 없으면 「확인 안 됨 — KOS 원문 필요」로 남기고 무엇을 받아야 하는지 적어라.
3. [수납하기] 표시 조건 · 「수납되지 않은 금액」 경고 조건 · 「수납 필요」 금액 계산을 코드로 추적해, **경고는 뜨는데 금액 0 · 버튼 없음**이 어떻게 동시에 나오는지 설명.
4. 두 번째 블랙필이 「시술 전」인 이유(KOS 강제 완료가 DAY 에 안 닿음 / 매칭 실패 / 기타).
5. 조합 표: 단계(시술 중 · 귀가 대기 · 귀가) × 수납 추가 시점(사전 · 귀가 대기 이후) × 시술 완료 경로(DAY 버튼 · KOS 강제) → 버튼 · 금액이 맞게 나오는지(코드 근거).
6. 웹 · 앱 둘 다 같은 판단을 쓰는지.

## 7. 하지 말 것

- 코드 · 문서 수정, 커밋 · push · PR, DB 쓰기, KOS 로그인 · KOS 쓰기, 로컬 스택 띄우기(dev 와 같은 DEMO 를 건드린다).
- 고치는 방법을 **결정하지 마라** — 후보와 영향만 쓰고 「정할 것」으로 모은다.
- 환자 실명 · 키 · 토큰을 리포트에 적지 마라(「홍길삼」은 DEMO 테스트 이름이라 써도 된다).

## 8. 검증 · 리포트 형식

```
질문마다 답 + 근거(62ae72a5:파일:줄 · DB 쿼리 결과 요약 · 로그 시각). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

리포트 머리에 **3줄 요약**(건별 원인 한 줄), 끝에 **「정할 것」 목록**과 **「고칠 자리」 파일 목록(백 · 웹 · 앱 구분)**.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_0f3645f9-2804-4417-a607-85a8ac1f3139 --from term_62c985bd-2c4f-4eef-9b55-6337675520a5 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
