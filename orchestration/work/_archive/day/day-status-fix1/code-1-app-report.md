# day-status-fix1 code 1 (mobile) 결과 보고
## 상태: done

## 수행 — 파일 · 화면 (#352 A4 · A5 앱 몫만 · #353 = 앱 해당 없음)
- `app/lib/model/reservation.dart` — `DetailCustomer.phoneticName` 추가 · `customer.phoneticName`(snake `phonetic_name` 도) 파싱 · 없음 = null. `reservation.end` 파싱은 그대로.
- `app/lib/core/reservation_copy.dart` — `resPassportName`('성명(여권)') → `resPassportNamePron`('성명(여권)/발음') · `resNamePron`('이름/발음') (SPEC 글자 그대로).
- `app/lib/ui/reservation_detail.dart` — 예약 상세(U-26)
  - 고객 첫 줄 = 모든 고객: 외국인(`isDomestic == false`) 「성명(여권)/발음」 · 내국인과 국적 빈 고객(`isDomestic` null) 「이름/발음」(OQ-D90). 값 = `{이름} / {발음}` · 발음 null/빈값 = 「—」(OQ-D89). 외국인 이름 = 지금 성명(여권) 줄 값(`passportName`) 그대로 · 내국인 = `customer.name`. key `resv-detail-name-pron`.
  - 「예약 일시」 = `{date} {start}` (끝 시각 글자 없음) · key `resv-detail-when`.
- 테스트: `app/test/support/resv_fixtures.dart`(`phoneticName` 인자 → `phonetic_name`) · `app/test/model/reservation_model_test.dart`(phoneticName 파싱 snake/camel · null · `reservation.end` 그대로 읽음) · `app/test/ui/reservation_ui_test.dart`(A-63: 외국인 「성명(여권)/발음」 `ANNA SMITH / —` · 「성명(여권)」 단독 없음 · 예약 일시 `2026.11.25 10:00` · `10:00-10:30` 없음 / 새 시험 2개: 내국인 `홍길동 / 홍길똥` · 국적 빈 고객 「이름/발음」 `김국적 / —`).

## 검증
- `flutter analyze` — No issues found.
- `flutter test test/model/reservation_model_test.dart test/ui/reservation_ui_test.dart` — 39 passed, 0 failed (바꾼 시험 파일만).
- `flutter build ios --no-codesign` — ✓ Built Runner.app (21.4MB).
- 서명 · TestFlight · 실기기 = 사용자 몫(pending).

## 계약 대조
- SPEC-003 개정 ㉗ ① 줄 이름 · 꼴 · null 「—」 — 같음. ② `{date} {start}` · `reservation.end` 응답 유지 — 같음.
- 키 이름 `customer.phoneticName` — backend 워커 diff(`schemas/reservation_detail.py` `phoneticName=cu.get("name_pronunciation")`)와 같음.
- 앱 = 읽기 전용 그대로(수정 칸 · 쓰기 없음).

## 이슈 · 코디가 확인할 것
- 문구 상수 `resPassportName` 은 이 줄 외 쓰는 곳이 없어 새 두 상수로 바꿈(다른 파일 참조 0 — grep 확인).
- `dart format` 은 레포에서 강제되지 않음(원본도 미적용) — 재포맷하지 않음.
- 「사용자가 실물에서 만날 자리」: 앱 예약 상세 고객 칸 첫 줄이 내국인에게도 생김(줄 하나 늘어남) · 예약 일시 끝 시각 사라짐. 새 앱 빌드 배포 전에는 옛 앱이 그대로 보임.
