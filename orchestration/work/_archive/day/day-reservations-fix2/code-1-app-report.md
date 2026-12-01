# code-1 app(mobile) 결과 보고 — Delivery #306 ~ #309 앱(app/)

## 상태: done (커밋 · push · PR 안 함 — 워크트리 변경만)

순서: A → D → C → B. 진행 기록: `code-1-app-progress.md`.

## 수행 — 묶음별 바꾼 파일

### A 현황판(#306 · DAY-SPEC-006 개정 ⑰ · DAY-SPEC-003 2026-11-30 ①)
- `app/lib/ui/reservation_table.dart`
  - `resHour = resSlot × 2` 없앰.
  - 행 기본 높이 = `resSlot` 70, 행 단위 = `resRowMinutes` 30.
  - 분 → 세로 식(`lineH` · 행 높이 · `inLine`)이 `/ 30 × 70` 하나로 바뀜.
  - rows 없을 때 대체 행 = 30분.
  - 머리 주석의 「1시간」 글자를 고침.
- `app/lib/model/reservation.dart`: `phoneRows()` 의 대체 행을 30분으로 바꿈(`rowMinutes`). 폰 목록 시간 머리 = 서버 rows 그대로(30분).
- 배치 값(`rows` · `cards` · `lane` · `line` · `startMin`/`endMin` · `bands` · `time_gray_spans` · `open_min`)은 이름 · 읽기를 바꾸지 않음. 서버 값 그대로 그림.

### D 문진 /q(#309): 앱 몫 없음
앱에는 /q 가 없고 QR 만 있다(research §2-4 · DAY-SPEC-003 2026-11-30 ④). 바꾼 파일 0.

### C 상세 표시(#308 · DAY-SPEC-007 고침 10 ⑥ ⑦ ⑨ ⑮ ⑯ ⑰ · 보충 2 · DAY-SPEC-003 2026-11-30 ②)

**`app/lib/model/reservation.dart`**
- 새 `TreatmentRound`(`round{used, total, current}`)
  - 글자 = `{used}/{total}`. `used` 가 null 이면 `{current}/{total}`. 숫자가 빠지면 빈칸.
  - 옛 서버 `rounds` 글자는 `round` 가 없을 때만 씀(#308 rollback 줄 — 앱이 먼저 나가도 깨지지 않음).
- `PreviousVisit` 에 칸 추가: `receptionAt`(→ `HH:MM`) · `procedureDoctors[]` · `skipped[]` · `paid` · `dischargeReason`(snake · camel 둘 다 읽음).
  - 새 목록이 없는 옛 서버면 `procedureDoctor` 한 명으로 대체한다.
- `ResvDetail.health` = 뱃지 글자 목록(`List<String>?`).
  - 글자가 아닌 옛 `{question, answer}` 줄은 읽지 않음 — 다른 칸으로 채우지 않는다.
  - `Questionnaire.answers` 는 없앰.

**`app/lib/ui/reservation_detail.dart`**
- 건강정보 = 주황 둥근 뱃지(웹 `ui.badge('warning','sm')` · `.cc-risk` 꼴 — `Ms.yellow100` / `Ms.yellow` · 둥근 999 · 최소 높이 24). 글자 = 서버 값만. 문진이 없으면 「문진 전」 그대로.
- 회차 = `{used}/{total}`. 「회」 없음 · 숫자 검은색(`gray800`).
- 이전 방문 카드
  - 날짜 옆 작은 접수 시각 `HH:MM`(좁으면 다음 줄로 감김).
  - 「시술」 = 원장 전부 `이름 · 이름 원장`. 빈 목록이면 빈칸.
  - 「미진행」 = 흐리게(0.5) + 배지.
  - 「수납」은 0 · null 이면 숨김. 「귀가 사유」는 있을 때만.

**`app/lib/core/reservation_copy.dart`**: `resPrevDoctors` · `resPrevSkipped = '미진행'` · `resPrevPaid = '수납'`. 글자는 SPEC 고침 10 ⑨ ⑰ · 보충 2 그대로.

**서버 판정 그대로 둔 것(앱 코드 변경 없음)**: 신분확인 「O」/「미확인」(`identity.confirmed`) · `actions.passportScan`.

### B 쓰기 흐름(#307): 앱 몫 없음
앱에는 단계 쓰기가 없고, `ToastBus` 가 이미 한 장만 보여 준다(DAY-SPEC-003 2026-11-30 ③ ④). 바꾼 파일 0.

### 테스트(바꾼 것만)
- `app/test/ui/reservation_table_test.dart`: 30분 행 기준으로 다시 씀.
  - 행 높이 lines × 70 · 15분 = 반 행 · 60분 카드 두 조각 · 아래 줄 자름 · 동행 띠 · 회색 · 현재 시각 선.
  - 대체 행 30분 · 정각 아닌 오픈(22:45) · 24:00 잘림.
- `app/test/support/resv_fixtures.dart`: rows 30분 · `round` · `health` 인자.
- `app/test/ui/reservation_ui_test.dart`
  - 폰 머리 10:30 행 · `1/3`(「회」 없음).
  - 건강 뱃지(`켈로이드 체질` · `페니실린` · `임신/수유` — SPEC 케이스 표 글자).
  - 이전 방문: 접수 시각 · `김 · 이 원장` · 미진행 · 수납 0 숨김 · 귀가 사유.
- `app/test/model/reservation_model_test.dart`: `round` 글자 변형 · 옛 `rounds` 대체 · 이전 방문 새 칸 snake/camel · 폰 대체 행 30분.

## 검증 — 명령과 결과
Flutter 3.44.8 (`/Users/kknaks/fvm/versions/3.44.8/bin`). PATH 에 flutter 가 없어 fvm 경로를 썼다.

| 명령 | 결과 |
|---|---|
| `flutter test` table + model(A 묶음) | 14/14 통과 |
| `flutter test` model + reservation_ui + table(C 묶음) | 33/33 통과 |
| `flutter test` reservation_state + scan_fix(바꾼 fixture 를 쓰는 파일) | 17/17 통과 |
| `flutter analyze`(통합) | No issues found |
| `flutter build ios --no-codesign`(통합) | ✓ Built Runner.app (21.4MB) |

- 첫 C 실행에서 1건 실패: 태블릿 이전 방문 머리 Row 가 넘침. 머리를 `Wrap` 으로 바꿔 고쳤다.
- C 묶음 테스트는 실수로 같은 명령을 두 번 돌렸다(결과 같음).
- 전체 스위트는 돌리지 않았다(지시대로). 서명 · TestFlight · 실기기는 사용자 몫 — pending.

## 계약 대조
| 계약 | 앱 |
|---|---|
| A `rows[] {start_min,end_min,lines}` · `cards[]` · `time_gray_spans` · `open_min` — 이름 그대로 · 30분 · 기본 높이 70 | 같음 |
| C `round{used,total,current}`(살아 있는 작업 `used` null) | 같음 — `{used}/{total}` · null 이면 `{current}/{total}` |
| C `previousVisits[]`.`receptionAt` · `procedureDoctors[]` · `skipped[]` · `paid` · `dischargeReason` | 같음(camel · snake 둘 다) |
| C `health` = 뱃지 글자(값만) | `List<String>` 으로 읽음. backend 진행 중 `policies/questionnaire.py risk_badges -> list[str]` 와 꼴이 같다 |
| C `actions.passportScan` · 신분확인 = 서버 판정 | 그대로 읽음(앱 계산 없음) |
| B · D | 앱 몫 없음 |

## 사용자가 실물에서 만날 자리
- 아이패드 예약현황 표: 30분마다 시간 칸이 생기고 한 칸 높이가 70이다. 60분 예약은 두 칸에 걸쳐 그려진다.
- 폰 예약 목록: 10:00 · 10:30 처럼 30분 단위 머리가 붙는다.
- 앱 예약 상세
  - 건강정보가 주황 뱃지로만 보인다(질문 줄 없음).
  - 시술 회차가 `1/5` 꼴로 보인다.
  - 이전 방문 카드에 접수 시각 · 원장 여러 명 · 미진행 · 수납 · 귀가 사유가 보인다.

## 이슈 · 코디가 확인할 것
1. backend 앱 JSON(`schemas/reservation_detail.py`)은 이 시점에 아직 옛 꼴(`rounds` 글자 · `HealthLine{question,answer}` · `procedureDoctor`)이다. 앱은 새 이름을 기준으로 읽는다.
   - backend 가 계약 이름(`round` · `receptionAt` · `procedureDoctors` · `skipped` · `paid` · `dischargeReason` · `health: list[str]`)으로 내보내야 화면에 나온다.
   - 옛 서버와 짝일 때: 회차 · 시술 원장은 옛 칸으로 대체하지만, 건강정보 뱃지는 비어 보인다(옛 질문 줄은 읽지 않음).
2. `receptionAt` 꼴은 계약에 정해지지 않았다.
   - 앱은 `HH:MM` 글자와 ISO 둘 다 받는다. ISO 면 서버 오프셋 그대로 시각 자리를 잘라 쓴다(앱 시간대로 바꾸지 않음).
   - backend 는 병원 시간대 오프셋이 붙은 ISO 나 `HH:MM` 으로 줘야 한다. UTC `Z` 로 주면 시각이 틀린다.
3. 「수납」 금액 글자 꼴은 SPEC 에 없다. 같은 화면 수납 정보 꼴 `n 원`(`resWon`)을 썼다.
4. 「미진행」 배지 모양(회색 사각 작은 배지)과 건강 뱃지 글자 크기(12)는 시안이 없어 웹 클래스를 보고 맞췄다. 시안이 나오면 대조가 필요하다.
