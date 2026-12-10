# [researcher] 방문별 수납액 붙이기 (상담단계 2)

너는 **procedure-hub `researcher` 워커**다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/상담부위결정/orchestration/roles/procedure-hub/researcher/role.md` (+ 같은 폴더 rules · skills · tools · workflow).

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/상담부위결정` · 코디와 같이 쓴다. `reference/2026-12-03-counseling-data/상담단계/` 밖은 만들거나 고치지 마라. 앞 발주(머리꼬리.csv)는 건드리지 않는다.

**이번 발주는 딱 한 가지만 한다(§6).**

## 1. 읽을 것

- `reference/2026-12-03-counseling-data/README.md` — 자료 지도
- `orchestration/work/phub-consult-memo/_RESUME.md` §2 결정

## 2. 배경

상담 메모를 볼 때 그 방문에서 고객이 얼마를 냈는지(수납액)를 같이 보려 한다. 상담 메모 방문(`원본/kos-raw/_extract/myeongdong_consult_order_memos.csv` 의 `consultationMemo` 가 있는 1,965 방문)마다 수납액을 붙인다.

## 3. 수납액 기준 (사용자 확정 · 2026-12-03)

- **그날 실제로 들어온 돈.** 카드 · 현금 · 간편결제 · 이체 · 플랫폼 결제 = 수납
- **선불카드(PREPAID_CARD)로 차감한 것은 빼고, 취소(CANCELED)는 뺀다**
- 선불카드 **충전**은 그날 들어온 돈이므로 수납에 넣는다(충전 데이터: `getPrepaidCardChargingEvents` 등 — 거래 목록에 이미 들어 있는지 먼저 확인하고 이중으로 세지 마라)
- 같은 고객 · 같은 날 방문이 둘 이상이면 어느 방문에 붙였는지 판단 칸에 쓴다

## 4. 입력

- 방문: 위 CSV(scheduleId · startUtc) + `원본/kos-raw/*/raw/getScheduleDetail/*.json`(방문의 visitor.id · 일정)
- 거래: `원본/kos-raw/*/raw/getTransactionStatistics/*.json` — 방문 id 가 없고 visitorId · lastUpdatedPaymentDateTimeUtc · paymentType · status · cost.totalAmount 가 있다. **고객 + 날짜(KST, Asia/Seoul)** 로 방문에 잇는다. 수집분 9개가 기간이 겹치므로 같은 거래를 두 번 세지 않게 한다(purchaseId · 승인번호 · 시각 등으로 중복 제거 — 기준을 보고)
- 코디가 본 것: 거래는 9월부터(8월 2건). 그 밖의 원천(`getPurchaseSummaries` · `getPurchaseItemStatistics` 등)이 수납 판단에 더 맞으면 근거와 함께 보고만 하고, 기준(§3)은 바꾸지 않는다

## 5. allowed_paths

- `reference/2026-12-03-counseling-data/상담단계/수납.csv` (UTF-8 BOM) + 쓴 스크립트

## 6. 할 일 — 이것 하나

1,965 방문마다 한 행: `scheduleId · 방문일(KST) · 수납액 · 거래 수 · 선불카드 차감액(참고) · 취소 거래 수(참고) · 판단`

- 거래가 없으면 수납액 빈칸 + 판단에 이유(8월 수집 없음 / 그날 거래 없음 / 고객 id 못 찾음 등)
- 금액은 원 단위 정수

## 7. 하지 말 것

- 메모 내용 분석 · 묶음 · 표준화 · 통계 리포트 — 하지 않는다
- 기준(§3)을 바꾸지 않는다. 애매하면 판단 칸 + 완료 보고 「정할 것」

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · 테이블/컬럼 · API 응답 실물). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- 1,965 방문 전부 한 행씩(빠짐 0)
- 숫자: 수납 붙은 방문 수(월별) · 거래 총수(중복 제거 전/후) · 어느 방문에도 안 붙은 거래 수와 이유 · 같은 날 여러 방문 수
- 무작위 5 방문: 원본 거래 json 과 손으로 맞춰 본 결과

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_feccd4ec-8139-4284-af12-2e159cfe21c7 --from term_412ff613-65ee-4d6a-ab26-6de3406fae5e \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 수납 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_feccd4ec-8139-4284-af12-2e159cfe21c7 \
  --text "[worker_done] researcher 수납 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_feccd4ec-8139-4284-af12-2e159cfe21c7 --text "[질문] researcher: <질문>" --enter`
