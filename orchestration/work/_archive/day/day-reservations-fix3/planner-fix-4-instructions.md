# planner — SPEC 고침 4(검수 3 WARN) + Delivery 갱신(#340 · #341 · #342)

근거 `review-doc-3-report.md`(같은 폴더). 같은 워크트리 · #981 에 커밋 · push(머지 금지). 끝나면 `planner-1-report.md` 끝에 「## 고침 4」 + `delivery-2-report.md`.

## A. SPEC 고침 4 (코디 기본값)

- **W1** = (a) — 앱 JSON `questionnaire` 에 **서버가 만든 값**을 싣는다(이름 제안 예 `questionnaire.inputAt` 또는 상태 글자 — 웹과 같은 원천). Rule 20 「서버가 만든다」 그대로. 007 `:625` · `:1111` · 003 `:123` ③ 을 이것으로.
- **W2** — `PUT …/schedule` 행에 「세 칸 키 없음 = 그대로(옮기기) · 빈 값 = 비움(창 — 통역 · 희망시술) · 귀가희망시각 비움 꼴 = 실물」 + 케이스 「옮기기 · 통역 있는 방문 → 통역 그대로」.
- **W3** — 기본값 2 그대로(DAY 칸 = 요청 안에서 바로 저장 · KOS 결과와 무관). 케이스 한 행 「세 칸 + 예약일 바꿈 · W4 `failed` → 통역 · 희망시술 저장 남음 · 일정 · 귀가희망시각 그대로 · 공용 실패 토스트」.
- **W4 · W5 · W6** — 리포트가 짚은 옛 문장(고객 단위 통역 · 「국적/통역」 · 「유입채널」 · E4 와 부딪치는 상태 줄 글) 전부 고침(grep 0 확인 · 이력 줄 · 취소선은 그대로).
- **기본값 6 보충** — 완료 조건 줄(`spec-007:794` · `:1084` · `20-spec.md`)에 「W4 가 키를 빼고 보낼 때 KOS 가 기존 `desiredDischargeDateTimeUtc` 를 **유지**하는지」 실물 확인을 같이 적는다.
- lint `--strict` products/day ERROR 0.

## B. Delivery 갱신

- 고침 3 · 4 로 **#340(A) · #342(C) 결과 계약이 낡았다**(migration 0045 칸 고객 → 방문 · W4 갈래 · [예약 변경] 세 칸 · KOS `update-reservation` 새 칸 · D5 SNS 추가 · 통역 빠짐 · E1 · E2 · E4). #341(B)은 E2 글자 정도.
- `start-delivery` 절차의 **갱신(contract_version 올림 · 같은 key)** 으로 세 Issue 본문 · digest 를 새 SPEC 커밋 기준으로 다시 결속한다(`delivery-1-report.md` 의 json · `gen.py` 재사용 · 결과 json 은 `delivery/` 에 `-v2`). 갱신 절차가 없거나 막히면 우회하지 말고 출력 그대로 보고.
- **승인 receipt 적용 금지**(사용자 몫 · 재승인).
- 계약 이름 표(BE ↔ 웹 · 앱)를 `delivery-2-report.md` 에 새로(특히 `visit.interpreter_language_code` · `reservation.interpreterLanguage` · `customer.sns` · `questionnaire.<입력 중 칸>` · 예약 변경 form 세 칸).

끝나면: `orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] planner 고침 4 · Delivery 갱신 완료 — <한 줄>" --enter`
