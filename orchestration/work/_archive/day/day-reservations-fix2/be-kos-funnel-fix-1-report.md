# be-kos-funnel-fix-1 결과 보고 — KOS 데모 지점 유입 category 바로잡기

## 상태: done (12 / 12 · 목록 다시 읽기 category≠FUNNEL 0행)

- 승인: 사용자 11-30 「지금 예약 현황이 안 열리는데 어떻게 고쳐?」 — 데모 지점 KOS 쓰기, 아래 12건만
- 레포 수정 · 커밋 없음. 12건 밖 쓰기 없음. prod · 다른 병원 키 · 사용자 브라우저는 쓰지 않았다.
- 스크립트: `/private/tmp/day-kos-ui-crash/fix.py`(허용 id 12개 밖이면 assert 로 거부) · `recheck.py` · 결과 `fix_result_*.json`
- 건마다 이 순서로 했다:
  1. 데모 지점 확인(`demo_check`)
  2. 전 `get-schedule-detail`
  3. 내부 `schedule/reservation/v2/commands/update-reservation`, 본문 = `{scheduleId, funnel: {funnel: <get-codes FUNNEL 의 같은 id 행 그대로 · category "FUNNEL">, funnelDetail: <지금 값 그대로>}}`
  4. 후 상세(0.5초 간격 다시 읽기)
  5. 전 · 후 전 칸 비교(`updatedDateTimeUtc` · `statusUpdatedDateTimeUtc` 만 뺌) — 유입 밖 칸이 바뀌면 멈추게 했다

## 건별 전 · 후

| 예약 id | 상태 | 응답 | category 전 → 후 | 다른 칸 바뀜 |
|---|---|---|---|---|
| `6b8c0ec4` | IN_PROGRESS | 200 · 0.19s | CODE_CATEGORY_UNSPECIFIED → **FUNNEL** | X(바뀐 칸 = `reservation.funnel.funnel.category` 하나) |
| `41d5a357` | CANCELED | 200 · 0.06s | → **FUNNEL** | X |
| `4c7b536c` | CANCELED | 200 · 0.06s | → **FUNNEL** | X |
| `a6af5c51` | CANCELED | 200 · 0.06s | → **FUNNEL** | X |
| `e756ecb6` | CANCELED | 200 · 0.06s | → **FUNNEL** | X |
| `52120b35` | CANCELED | 200 · 0.05s | → **FUNNEL** | X |
| `fa27500d` | CANCELED | 200 · 0.06s | → **FUNNEL** | X |
| `abec7310` | CANCELED | 200 · 0.13s | → **FUNNEL** | X |
| `fcdd84d6` | CANCELED | 200 · 0.07s | → **FUNNEL** | X |
| `7ba87e01` | CANCELED | 200 · 0.06s | → **FUNNEL** | X |
| `744d7fac` | CANCELED | 200 · 0.06s | → **FUNNEL** | X |
| `d22f4e1f` | CANCELED | 200 · 0.05s | → **FUNNEL** | X |

- **유입만 실은 부분 수정이 된다.** 상태 · 시간 · 자원 · 담당자 · 메모 · 상담사 모두 그대로였다.
- **CANCELED 예약도 수정을 받는다.** 취소 철회 · 다시 취소는 필요 없었다(상태 CANCELED 그대로).
- 유입 칸 `id · name · order · closed · default` 는 원래 get-codes 값과 같아 바뀌지 않았다.

## 목록 다시 읽기 (`get-schedule-list-items` · KOS 웹과 같은 본문)

| 범위 | 행 | `funnel.funnel.category != FUNNEL` |
|---|---|---|
| 1 · 2 단계 뒤 수정일 11-30 | 54 | **0** |
| 수정일 11-01 ~ 11-30(하루씩) | 363 | **0** |
| 방문일 11-20 ~ 12-10(하루씩) | 149 | **0** |

- 1 · 2 단계 뒤 코디 터미널에 「수정일 목록 살아남 — 사용자 새로고침」을 먼저 보냈다.
- 이번 수정으로 12건의 `updatedDateTimeUtc` 가 11-30 으로 바뀌었다. 그래서 오늘 「수정일」 목록에 12건이 함께 보인다(모두 FUNNEL 이라 문제없음). KOS 감사 이력에 수정 12건이 남는다.

## 남은 것 · 주의

- 화면 쪽 확인: 사용자 새로고침으로 「예약 내역」이 뜨는지 실제 브라우저로는 **확인 안 됨**이다. 근거는 앞단 변환 규칙과 목록 데이터 0행이다.
- DAY 재발 막기는 이번 범위 밖이라 레포 수정 없음이다. 그대로 두면 다음 DAY `reserve` · `update-reservation`(유입 포함)이 또 `category ""` 를 보낸다. → `be-kos-ui-crash-1-report.md` 「DAY 재발 막기 후보」(`_funnel_body` 에 `"FUNNEL"`)를 먼저 고칠 것.
- prod KOS 의 같은 행은 범위 밖이라 **확인 안 함**이다.
