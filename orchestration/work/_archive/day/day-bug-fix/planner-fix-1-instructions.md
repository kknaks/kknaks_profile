# [planner] SPEC 개정 1 고침 1 — review-doc-1 WARN 8 반영

같은 터미널이면 앞 맥락 그대로. 검수 리포트: `/Users/kknaks/orca/workspaces/kknaks_profile/day-bug-fix/orchestration/work/day-bug-fix/review-doc-1-report.md`(판정 WARN · FAIL 0).

## 코디 결정(기본값 — 사용자에게 통보함 · 다시 열지 마라)

| 검수 | 결정 |
|---|---|
| W3 취소 · 노쇼 경고 | **취소 · 노쇼 방문은 경고 없음 · 버튼 없음**(카드 배지와 같게 — 사용자 근거 「체크가 **뜨면**」). 「단계 무관」은 내원 단계(flow_step) 뜻. 006 ㉒ 표면 표의 취소 · 노쇼 카드도 3줄 [수납 필요] 없음(지금 코드 그대로) — R1 부채(SPEC 「취소 카드 배지 회색」)는 코드 쪽으로 SPEC 을 맞춘다 |
| W6 셸 없는 화면 | 바운스 막기는 **직원 셸(`.day-app`) 화면만**. 셸 없는 화면(로그인 · 약관 · 문진 `/q` · 에이전시)은 지금 그대로(고객 폰 · 태블릿의 당겨서 새로고침 유지). 바탕 셸 색도 셸 화면만 |
| OQ-D89 금액 0 버튼 글자 | **「수납하기」**(사용자가 쓴 말). 금액 > 0 이면 지금 글자 그대로 |
| OQ-D90 선불 차감 0 | **0 원으로 보임**(같은 칸 「할인 금액 0 원」과 같은 꼴) |
| 검수 의견 ⑧ `visitType` | 빼라(앱이 안 쓰는 칸). `englishName` · `prepaid` 는 추가만 유지 |

## 고칠 것

1. **W1** 조합 표에 「C 5(5회권 오늘 삼) · L 2 · F 1」 줄 추가 · 결과 = OQ(새 정책 짓지 마라) · Delivery 확인 조건 「`count` > 1 항목 + 같은 옵션 수납필요 줄 실물 dev DB SELECT 로 있는지만」.
2. **W2** U-9 고침 21 문단에 템플릿 자리 `reservations_detail.html:353 · 357-361 · 392-399`(단계 필터 · `due > 0`) 같이 고침 · 취소 · 노쇼(`CUT_STAGES`)는 정책에서 명시적으로 뺌.
3. **W3** 위 결정대로 007 `:399` · `:1249` 케이스 · 006 ㉒ 표면 표 취소 · 노쇼 줄.
4. **W4** 미리보기 열: 고른 고객 `is_new` null = 뱃지 없음(**지금 [초진] → 바뀜**) · 고른 고객 없음 = 지금처럼 [초진].
5. **W5** 007 `:383` 등식 · 옵션가 몫 = 006 ㉒ ⓑ 가리킴.
6. **W6** 002 ㊸ · 「스크롤 — 루트」 행 범위 = 셸 화면만 · 셸 없는 화면 지금 그대로(이유 한 줄).
7. **W7** 줄 번호 `dtos/reservation.py:148` · `queries/reservations.py:175`.
8. **W8** 006 조합 표 취소 줄에 「F 에도 안 셈 · 플래그 표면은 취소 줄도 봄 → 금액 0 · 버튼 「수납하기」」.
9. **OQ-R53 VAT** 확인 조건에 ① 옵션 전체 `price_amount = supplied_amount + vat_amount (+ tax_free_amount)` 성립 비율 ② `vat_amount` null 가지도 같이 고친다는 문장.
10. OQ-D89 · D90 닫음(위 결정 · 근거 「코디 기본값 12-10 · 사용자 통보」) · `visitType` 제거.
11. lint `--strict` products/day ERROR 0.

## 금지
결정 다시 열기 · 새 정책(위 표 밖) · 커밋 · push · PR(다음 지시에서).

## 보고
`planner-fix-1-report.md`(같은 폴더) — W1 ~ W8 · 결정 5 반영 자리 표. 끝나면:
`orca terminal send --terminal term_0f3645f9-2804-4417-a607-85a8ac1f3139 --text "[worker_done] planner 고침 1 완료 — <한 줄>" --enter`
