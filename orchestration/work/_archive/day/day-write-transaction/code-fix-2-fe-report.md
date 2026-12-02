# code 고침 2 — frontend(qa-1 로컬 웹 실물: 409 뒤 예약 상세 · 6초 넘김 · 500)

워크트리 `day-write-transaction`(커밋 · push 없음). 근거 `qa-1-report.md` 「사용자가 실물에서 만날 자리」 1 ~ 3 · O2 · 스크린샷 17 · 20 · 21 · 47 · 48 · 50 · 54.
서버 파일 · 템플릿은 건드리지 않음. 새 글자 없음.

## 바꾼 파일

| 파일 | 무엇 |
|---|---|
| `backend/day/static/day.js` | 아래 세 가지(+31줄) |
| `scripts/frontend/tests/res-detail-refused.test.mjs`(새) | 실제 day.js 함수 4건 |

## 원인 · 고침

1. **409 `conflict` 뒤 상세가 회색 · [귀가 처리] 없음 · 옛 관리실(47 · 48 · 50).** 다시 읽기는 이미 됐다(`resWriteRefused`).
   탭 B 가 탭 A 의 쓰기가 반영 대기인 동안 다시 읽어서, 서버가 그 상세를 `data-day-res-wait`(A 의 writeId) · 버튼 꺼짐으로 그렸다.
   그런데 A 의 쓰기가 6초 안에 확인되면 `write_settled` 가 나가지 않는다(`write_settle.announce` = handoff 행만).
   그래서 B 의 상세가 다시 읽힐 계기가 없었다.
   → **`resWaitElsewhere`**: SSE `reservation`(확인으로 DAY 값이 바뀐 신호) 때 열린 상세의 `data-day-res-wait` 가 이 화면 `resWaits` 에
   없는 것(다른 탭 · 다른 직원의 쓰기)이면 상세도 다시 받는다 → 버튼이 살아나고 지금 값으로 그려진다. 자기 쓰기는 지금처럼 `write_settled` · 응답 confirmed 가 처리한다.
   409 토스트는 OQ 미정 그대로(빈 값 · 그리지 않음).
2. **6초 넘김(pending · unknown) 뒤 「아무 표시 없음」(17 · 20 · 21).** 응답 `day:res-queued` 반영 대기 → `resLock` 이 `[data-day-res-lock]`(귀가 처리 등)만 껐고,
   바로 KOS 로 가는 상담사 · 관리실 고르기 버튼은 켜진 채라 다시 누르면 409 였다.
   → **`resLock(on)`** 이 hx-put 고르기(`[data-day-res-pk]` 안 `input[hx-put]` 이 있는 것)의 버튼도 끈다. 서버가 반영 대기 상세를 그릴 때(`live and wait` → disabled)와 같은 모양이다.
   고른 값 글자는 그대로 둔다(옛 값으로 되돌리지 않음). 풀기는 지금처럼 `write_settled` → `resSettle` → 상세 다시 받기(21 에서 풀리는 것 확인됨). 진행 막대는 그대로.
3. **500 뒤 상세가 「누르기 전」 그대로(54 · B1).** [귀가] · [예약 취소] 확인 창은 상세 `<dialog>` 밖이다(`#modal-root` 안 형제 · `reservations_detail.html:313-316`).
   그래서 `resWriteRefused` 의 `closest("[data-day-res-detail]")` 가 못 찾아 다시 읽지 않았다. 409 · `kos_rejected` 도 같았다.
   → 확인 창이 `#modal-root` 안이면 열린 상세를 찾아 다시 받는다. B1 처럼 KOS 쪽은 끝났으면 다시 읽은 상세가 지금 단계로 그려진다.

## 500 토스트 — 확인 결과(미결)

- 500 은 `X-Day-Error` 가 없어 공용 처리(`htmx:responseError` → `template[data-day-toast-on="<status>"]`)로 간다.
  그런데 예약 현황 페이지에는 그런 틀이 없다(`board.html` 에만 403 · 413). 그래서 **500 토스트는 지금 어디에도 안 뜬다.**
- 500 용 승인 글자가 없어서 짓지 않았다(`MESSAGES["invalid_request"]` 「요청이 올바르지 않습니다」는 뜻이 달라 쓰지 않음). 이번 고침으로 상세는 다시 읽히니 「멈춤」은 없어진다.
- 토스트까지 원하면 결정이 필요하다. ① 500 글자를 정해 `base.html`/`reservations.html` 에 `data-day-toast-on="500"` 틀을 두기 ② 기존 글자 재사용.

## 검증(바꾼 것만 1회)

- node --test: 새 `res-detail-refused` 4건 + 같은 코드를 쓰는 예약 테스트(`res-detail-refresh` · `res-browser` · `res-notice` · `res-inhouse` · `res-companion` · `board-room-view`) = **50 passed**.
  `write-pending` 포함 11 passed.
- eslint(day.js · 새 테스트) · prettier --check 통과.
- pytest: 서버 · 템플릿 변경 없음이라 돌리지 않음.

## 주의

- 1번은 반영 대기 상세가 `reservation` 신호마다 다시 받는다(다른 사람 쓰기가 아직 대기면 같은 잠금으로 다시 그림 · 신호가 있을 때만이라 반복 없음). SSE 가 끊기면 지금처럼 새로 고침까지 남는다.
- 2번은 화면 잠금만이다. 다른 탭에서 연 상세는 서버가 그린 잠금(`live and wait`)으로 같은 모양이 된다.
- 409 뒤 [귀가 처리] 가 「사라지는」 것은 서버 템플릿 조건(`ed.discharge` · 반영 대기 그림)이다. 이번 고침은 대기가 끝나면 다시 읽어 돌아오게 할 뿐, 대기 중 모양은 바꾸지 않았다.
