# [qa] 실물 2 — 현황판 시술실 이동 → [복귀하기] (사용자 12-02 「확인해」 · 데모 새 구매 허락)

같은 방식(qa-1): 로컬 스택 + KOS 데모 · 시스템 자리에도 직원 테스트 계정(`~/.config/day/kos-test-account.env`) · 공유 시스템 계정 금지 · 사용자 포트 금지 · 끝나면 스택 내리고 `(local)` 해제. **이번엔 코드 = 워크트리 HEAD `cf2eba05`**(PR #318 최신 · backend 는 쉬는 중 · 고정 사본 대신 HEAD 그대로).

1. **데모 지점에 시술권 1건 만들기(허락됨)** — KOS 웹(데모 `6a793cd92416d118817a09b1` · 직원 테스트 계정 · 브라우저)에서 「테스트」 고객(`visitorId 6b0e6ad57d1d849ac16e9f52`)에게 오늘 예약 1건 + 가장 싼 시술권 상품 1건 수납(KOS 웹 꼴 그대로 · HAR 명세 `/Users/kknaks/git/toy_pr2/kknaks_profile/reference/2026-12-02-kos-har/` 참고). 결제 수단은 현금 등 실제 돈이 안 나가는 것. **새 구매는 이 1건만.**
2. 로컬 DAY 에서 그 방문을 접수 → [시술 대기](시술권 줄) → **현황판에서 시술실 이동** → **[복귀하기]가 켜지기까지 시간**(누른 시각 → 버튼 켜짐 · 3회) + 응답 `writeStatus` · `external_outbox` 확정 시각 · 스크린샷. [복귀하기] 누름 → 원래 방 · 시간. **반영 대기 중 같은 방문 다른 조작 = 409 → 화면이 다시 읽히나**(현황판).
3. 사진 탭(시술 줄 차트) 열어 사진 올리기 · 지우기 1회(시간 · 확정).
4. 정리: 방문 귀가 · 예약 취소 · 시술권은 KOS 웹에서 환불/취소(되돌릴 수 있는 만큼) — 전후를 report 에.

리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/work/day-write-transaction/qa-2-report.md` + 스크린샷 `qa-2/`. 완료 보고 두 채널(subject 「qa 완료: 실물 2 복귀하기」).
