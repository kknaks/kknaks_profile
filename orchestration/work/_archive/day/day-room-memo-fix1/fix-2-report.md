# fix-2 — `get-visitors` 목록 응답에 `memo` 칸이 실리나

- 2026-12-10 ~17:58 KST · KOS 데모 지점 · **테스트 계정**(DAY 시스템 계정 아님) · 브라우저 UA · 읽기 조회만
- 값은 출력하지 않았다. 칸 유무 · 길이 · 일치 여부만 적는다.

## 결론: **memo 칸 있음** (확인됨)

| 항목 | 결과 |
|---|---|
| 조회 | `visitor/v2/queries/get-visitors` `{indexOfPage:0, countInPage:20, sort:{by:lastVisitedDateTimeUtc, order:DESC}}`. DAY 1시간 회차와 같은 본문이다(`emr/kos/sale_reads.py:351-356` · 크기 `CUSTOMER_PAGE_SIZE=20` `services/emr_kos_keys.py:51`) |
| 첫 장 | 20건(전체 744명) |
| `memo` 키 | 키 없음 0 · null 0 · 빈 문자열 19 · **값 있음 1** |
| 차트 744 | **첫 장에 나옴**(index 1). 목록 `memo` 길이 16 = 단건 `get-visitor` `memo` 길이 16 · **문자열도 같음** |

fix-1 의 후보 A(`mapper_kos_keys.customer_row` 에 `memo → customer_notes` 추가)의 원천 칸이 목록 응답에 실제로 있다. 빈 값은 `""` 로 온다. `text("")` 는 None 이 되므로, 비운 특이사항은 NULL 로 반영된다.

## 로그아웃

- 이번 토큰: `common/v1/user/commands/sign-out`(Bearer · 본문 `{}`) → 200. 같은 토큰으로 다시 조회하면 401 이므로 로그아웃이 된 것을 확인했다.
- fix-1 때 남은 테스트 계정 세션이 3개 있었다(08:48:32Z · 08:48:45Z · 08:49:04Z · 같은 UA). 셋 다 fix-1 실행 시각대와 일치한다. `get-active-sign-ins` 로 이 3개만 골라 `revoke-active-sign-in` 했고, 모두 200 이었다. 다시 조회하니 테스트 계정 활성 로그인은 **0**이다.
- DAY 시스템 계정의 세션은 건드리지 않았다.
