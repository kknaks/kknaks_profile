# [qa] 실물 3 — dev ext 펜차트 서명본 P3 ~ P7 · 상담 시작 · 상태 조회(Delivery 증거 메우기)

너는 day `qa` 워커다. 역할 문서 `/Users/kknaks/orca/workspaces/kknaks_profile/day-동의서/orchestration/roles/day/qa/role.md`(+ 같은 폴더). 코드 = CENTURION_DAY dev `03262824`(워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-write-transaction` — 읽기만 · 코드 고치지 마라).

왜: Delivery #315 ~ #317 마감에서 하네스가 conformant 를 거절(`planner-delivery-close-report.md` §「review 증거」 표). 빈 증거 중 **dev 에서 실물로 메울 수 있는 것**을 ext 로 직접 부른다. 계약 = `/Users/kknaks/orca/workspaces/mediness-mediness/day-write-transaction-spec/products/day/20-spec/spec-009-pen-chart.md`(P1 ~ P7 · 케이스 표) · `spec-008-reservation-request.md` 개정 ②(ext 상담 시작 · 상태).

대상 = **dev 서버 `https://day-dev.medisolveai.com/api/ext`**(KOS = 데모 지점). ext 키 = `~/.config/day/ext-grants-dev-20261127.local.json`(값 출력 · 로그 · 리포트 금지). `X-Ext-Staff-Id` = dev ext 직원 목록에서 고른 DAY 직원 uuid. **고객 · 예약 = 데모 테스트 고객만**(`visitorId 6b0e6ad57d1d849ac16e9f52` 「테스트」 · `6b083e1b7d1d849ac15516cd` E2E) — dev DB 에서 그 고객의 예약(reservationId)을 읽어 쓴다(dev DB 읽기 `psql service=day-dev` · 터널 `ssh -f -N day-db` 뒤 끝나면 내림). 새 구매 · 다른 고객 · prod 금지. 이미지는 아무 작은 PNG(고객 사진 · 실제 서명 금지).

1. **P1 · P2**: 양식 목록 → 양식 이미지 1장(200 · 바이트).
2. **P3** 서명본 2장(다른 양식 2개) → 202 `{writeId, signedAgreementIds}` → **P7** 1초 간격 → `confirmed` 까지 걸린 초.
3. **P4** 목록에 그 2장 · **P5** 이미지 1장 바이트 = 올린 파일과 같은지(sha256).
4. **KOS 확인**: 데모 KOS 에서 그 고객 visitor-image `source=AGREEMENT` 에 2장이 보이는지(DAY 서버를 통하지 말고 읽기만 — 직원 테스트 계정 `~/.config/day/kos-test-account.env` · UA 끝 `(local-ref)` · **끝나면 그 로그인 해제**).
5. **P6** 1장 삭제 → 202 → P7 `confirmed` → P4 에서 빠짐 → **KOS 에서도 그 AGREEMENT 이미지가 사라졌는지**(OQ-P8 — 핵심). 남은 1장도 지워 정리.
6. 실패 꼴 한 번씩: P3 `X-Ext-Staff-Id` 없음 → 400 · 없는 양식 id → 404 `template_not_found` · P5 없는 id → 404 `signed_agreement_not_found` · 같은 `Idempotency-Key` 다시 → 같은 `writeId`.
7. ext 상담 시작 · 상태 조회(008 개정 ② — 경로는 dev `/openapi.json` 에서): 테스트 고객 예약 하나로 1회씩 · KOS 반영 확인(다시 읽기). 상담 시작이 그 예약 상태를 바꾸면 **끝나고 원래대로 되돌릴 수 있는지 먼저 보고** 안 되면 하지 말고 `[질문]`.

검증 결과를 `work/day-write-transaction/qa-3-report.md` 에 — 단계마다 요청 · 응답 코드 · 걸린 초 · KOS 확인 · PASS / FAIL(값 · 토큰 · 고객 이름 · 키 옮기지 마라). 남긴 데이터 0 확인. 완료 보고 두 채널(subject 「qa 완료: 실물 3」).
