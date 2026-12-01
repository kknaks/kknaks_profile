# [backend · 급함] KOS 데모 지점 유입 category 바로잡기 — 예약 목록 살리기

같은 터미널(앞 판 = `be-kos-ui-crash-1`) 맥락 그대로. 사용자 승인: 「지금 예약 현황이 안 열리는데 어떻게 고쳐?」(11-30) — **데모 지점 KOS 쓰기 허용(아래 12건만)**. 레포 수정 · 커밋은 여전히 금지 · 스크립트 `/private/tmp/day-kos-ui-crash/`.

## 할 것 (순서대로 · 매 단계 데모 지점 확인 통과 뒤)

1. **`6b8c0ec4`(IN_PROGRESS · 오늘 「수정일」 목록을 막는 1건)** 먼저: 내부 `schedule/reservation/v2/commands/update-reservation` `{scheduleId, funnel:{funnel:{get-codes FUNNEL 행 그대로 — category "FUNNEL"}, funnelDetail:<지금 값 그대로>}}`. 다른 칸이 지워지지 않는지 전 · 후 `get-schedule-detail` 대조. 부분 수정이 안 되면(다른 칸 지워짐 · 400) 멈추고 `[질문]`.
2. `get-schedule-list-items` 수정일 11-30 으로 다시 읽어 UNSPECIFIED 0 확인.
3. **취소 3건(`41d5a357` · `4c7b536c` · `a6af5c51` — 방문일 11-30)**: 같은 update 를 먼저 그대로. CANCELED 라 400 이면 `[질문]` 으로 멈춰라(취소 철회 → 수정 → 다시 취소는 코디 승인 뒤).
4. 1 ~ 3 이 되면 나머지 8건(`e756ecb6` · `52120b35` · `fa27500d` · `abec7310` · `fcdd84d6` · `7ba87e01` · `744d7fac` · `d22f4e1f`) 같은 방법.
5. 수정일 11-01 ~ 11-30 · 방문일 11-20 ~ 12-10 목록을 다시 읽어 `category != FUNNEL` 0 행 확인.

## 하지 말 것
위 12건 밖 쓰기 · 다른 칸 바꾸기 · 레포 수정 · 커밋 · prod · 다른 병원 키 · 사용자 브라우저.

## 보고
`be-kos-funnel-fix-1-report.md`(같은 폴더) — 건별 전 · 후(category · 다른 칸 O/X) · 목록 다시 읽기 결과. **1 · 2 가 끝나는 즉시 코디 터미널에 한 줄 먼저 알려라**(「수정일 목록 살아남 — 사용자 새로고침」). 끝나면 완료 보고 두 명령(subject 「backend 완료: 유입 category 바로잡기」 · 이번 dispatch 값 · 코디 `term_3449d8b5-d098-4bc3-9004-d939faef4448`).
