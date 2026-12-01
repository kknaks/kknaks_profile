# be-kos-ui-crash-1 결과 보고 — KOS 데모 지점 웹 「예약 내역」 목록 오류

## 상태: done

## 결론 한 줄

**우리 데이터(DAY 가 보낸 유입 `funnel.funnel.category = ""`)가 원인이다. KOS 앞단의 방어가 약한 것이 겹쳐 목록 전체가 깨진다.**
- 빈 category 는 KOS 에 `CODE_CATEGORY_UNSPECIFIED` 로 저장된다.
- 11-30 새 KOS 번들은 목록 행을 만들 때 유입 category 를 `dangerousNoDefault` 로 바꾼다. 이 값이 들어간 행이 목록에 한 줄이라도 있으면 그 자리에서 예외를 던진다.
- 그 예외를 띄우는 오류 안내 코드가 `failure.localizableString.key` 를 읽다가 다시 죽는다. 사용자 콘솔의 `Cannot read properties of undefined (reading 'key')` 가 이것이다.
- 2절 의심 후보 가운데 `+82` · `852` · `doctors: []` · 유입 없음 · 고객 유형 · 시험 데이터(P · R · S · T · 12-03 취소)는 이 오류와 **관계없다**(근거 4).

## 수행

- 레포 파일 수정 · 커밋 없음. KOS 쓰기 없음(읽기 `get-schedule-list-items` · `get-codes FUNNEL` · `get-schedule-detail` 1건만). dev DB 는 SELECT 만 했다.
- 데모 지점 확인(`check_demo_tenant` + `check_open_key_is_demo` · be-probe 와 같은 `demo_check`)은 스크립트마다 통과한 뒤에만 읽었다.
- 스크립트: `/private/tmp/day-kos-ui-crash/`
  - `list_items.py` · `analyze.py` · `enums.py` · `visit_items.py` · `codes.py`
  - 원본 응답 `rows*.json` 은 tmp 에만 두었다
- KOS 공개 정적 번들(`core-cf.kos-solution.com/reservation/*reservation-client_v26.1130.1.js` · remoteEntry)을 `bundle/` 로 받아 읽었다. 로그인 없는 정적 파일이고, 사용자 브라우저는 쓰지 않았다.
- 값 · 개인정보는 옮기지 않았다(id 앞 8자 · 키 모양 · enum 값만).

## 문제 행 표 (KOS 예약 id 앞 8 · 모두 `funnel.funnel.category = CODE_CATEGORY_UNSPECIFIED`)

| 예약 id | 고객 id | 만든 시각(UTC) | 상태 | 유입 id | 만든 쪽 | 깨지는 목록 |
|---|---|---|---|---|---|---|
| `6b8c0ec4` | `6afd1d37` | 11-25 03:07:34 | IN_PROGRESS | `e4818559` | **DAY dev `reserve`**(outbox 11-25 03:07:34 · body `category ''` · visit `96b6cdf6` · confirmed) | 수정일 **11-30**(오늘 01:30Z 수정) · 방문일 11-25 |
| `e756ecb6` · `41d5a357` · `52120b35` · `fa27500d` · `abec7310` · `fcdd84d6` · `7ba87e01` | `6b083e1b` · `6b083e1c` · `6b084223` · `6b08422a` | 11-26 14:11 ~ 14:28 | CANCELED | `4b4545c6` | **DAY 로컬 e2e 로 보임**(`/private/tmp/day-e2e-r3` · 로컬 DAY `127.0.0.1:11140` · 11-26 23:09 ~ 23:28 KST 실행 · 유입 넣은 W3 · W4 확인 스크립트) — dev outbox 에는 없음 | 수정일 11-26 · 방문일 11-29 · **11-30** · 12-01 ~ 12-04 |
| `744d7fac` | `6b083e1b` | 11-27 00:37 | CANCELED | `4b4545c6` | 같은 e2e 고객 — DAY 로컬로 보임(확인 안 됨) | 수정일 11-27 · 방문일 11-28 |
| `d22f4e1f` | `6b051a9e` | 11-24 08:35 | CANCELED | `4fb54670` | **확인 안 됨** — dev outbox 에 없음. 유입을 빈 category 로 보내는 곳은 DAY `writes._funnel_body` 뿐(KOS 웹이 만든 158+ 행은 모두 `FUNNEL`) → DAY 로컬 실행 후보 | 수정일 11-27 · 방문일 11-27 |
| `4c7b536c` · `a6af5c51` | `6b0ab559` · `6b0aba78` | 11-28 11:04 · 11:26 | CANCELED | `46903ea4` | **확인 안 됨** — 위와 같음(DAY 로컬 후보) | 수정일 11-28 · 방문일 **11-30** |

- 빠진 칸은 없다. **잘못된 값**이 문제다.
  - 유입 객체 키 `{id, category, name, order, closed, default}` 는 다른 행과 같다
  - `category` 만 `FUNNEL` 이 아니라 `CODE_CATEGORY_UNSPECIFIED` 다
  - 같은 유입 id `4b4545c6` 도 KOS 웹이 만든 158행은 `FUNNEL` 이다
- 오늘 화면이 깨지는 행:
  - 「수정일」 모드(기본 모드 · 앞단 초기 상태 `mode:"updatedDate"`) 11-30 → `6b8c0ec4` 1행(오늘 01:30Z 에 수정되어 오늘 목록에 들어옴)
  - 「방문일」 모드 11-30 → `41d5a357` · `4c7b536c` · `a6af5c51` 3행

## 근거

1. **앞단 코드(11-30 번들) 재구성**
   - 콘솔 1번째 줄 `4153.…js:1:7126` = 번역 함수 `t => i18n(t.key, t.payload ?? {})`
   - 그것을 부르는 곳 `5539.…js:8:273204` = `D.current.error({title: P.current(l.localizableString)})`. `l` 은 목록 상태의 `failure` 다
   - `failure` 는 `fetchByUpdatedDate / fetchByVisitDate(...).unwrap().then(m).catch(v)` 의 `v` 가 넣는다. `m` 안에서 던진 예외도 `v` 로 간다
   - 서버 오류는 use case 가 `cx.unknown()` · `accessBlocked()`(둘 다 `localizableString` 있음)로 바꾸므로 이 오류가 나지 않는다
   - **날것 JS 예외**만 `localizableString` 이 없어 `.key` 에서 죽는다
2. **예외를 던지는 곳**
   - `m` → 리듀서 `completeFetchFromListItems` → 행마다 `buildFromListItem` → `reservationFunnel: e.funnel ? Funnel.toModel(e.funnel) : undefined`
   - 유입 `funnel` 필드는 Code 변환기를 거친다. `category` 의 `toModel` = `convert(e, {from: CodeCategory, to: [FUNNEL, EXPOSURE_CHANNEL, … ROOM_CATEGORY], dangerousNoDefault: true})`
   - 허용 목록에 `CODE_CATEGORY_UNSPECIFIED` 가 없다. 그래서 `throw new Error("Can't not convert …")`
   - `buildFromListItem` 의 나머지 칸은 방어돼 있다(전화 포맷 try/catch · `??` 기본값)
3. **실물 대조** — `get-schedule-list-items` 를 KOS 웹과 같은 본문(`{tenantId:"", updatedDateTimeUtcFrom/To 또는 startDateTimeUtcFrom/To, limit:2000}`)으로 읽었다.
   - 수정일 30일(11-01 ~ 11-30): 유입 category 가 `FUNNEL` 이 아닌 행이 있는 날 = 11-26 · 11-27 · 11-28 · **11-30**. 나머지 날은 이 경로로 깨지지 않는다
   - 방문일(11-20 ~ 12-10): 11-25 · 11-27 ~ 12-04 가 깨진다. 11-20 · 11-23 · 11-24 · 11-26 · 12-05 이후는 정상이다
   - `get-codes FUNNEL` 15행은 모두 `category:"FUNNEL"` 이다
4. **후보 배제**(행마다 키 모양 · enum 값을 30일 이력 309행과 오늘 54행으로 비교)
   - 오늘 행에만 있는 **키 모양은 없다**
   - 오늘만 있는 값: 전화 `countryCode "852"` 7행(고객 `6b0d1285` · 오늘 DAY 예약) · 고객 유형 id `6afd069f` 7행(고객 `6affff06`)
     - 둘 다 앞단 변환에서 던지지 않는다. 전화는 `safeFormatPhone` try/catch 로 감싸 있고, 고객 유형은 목록 행 변환에 쓰이지 않는다
   - `+82` 는 지금 목록에 0행이다(be-probe 가 되돌림)
   - `doctors: []` 는 이력에도 287행이다. 유입 없음은 앞단이 `undefined` 로 넘긴다
   - be-probe 시험 행(P · R · S · T · 12-03 7건)은 유입이 없어 무관하다
5. **재현 근거(브라우저 없이)**
   - 문제 행이 없는 기간(예: 수정일 11-25 · 방문일 11-26)은 같은 변환 규칙으로 던질 행이 없다
   - **KOS 웹에서 그 기간을 열어 정상으로 뜨는지는 확인 안 됨**(사용자 브라우저 금지)
   - 11-30 이전 번들도 같은 `dangerousNoDefault` 였는지 **확인 안 됨**(예전 번들 없음 · 11-20 HAR 은 문제 행 생기기 전)

## 고칠 후보 (실행 안 함 · 코디 승인 뒤)

| # | 방법 | 본문 · 범위 | 확인할 것 |
|---|---|---|---|
| A | 문제 행 12건의 유입 category 바로잡기 — 내부 `schedule/reservation/v2/commands/update-reservation` | `{scheduleId, funnel: {funnel: {id, category: "FUNNEL", name, order, closed, default}(get-codes 행 그대로), funnelDetail: ""}}` | ① `funnel` 만 실은 부분 수정이 되는지 — `{scheduleId, counselor}` 만은 됨(probe-2 #6), 유입만은 **확인 안 됨** ② **CANCELED 11건**에 수정이 되는지 **확인 안 됨**. 안 되면 `revoke-canceled-reservation` → 수정 → `cancel-reservation` 3단계로 KOS 이력이 남는다 |
| A' | 오늘 화면만 급히 살리기 | `6b8c0ec4`(IN_PROGRESS) 1건만 A → 「수정일 11-30」 복구. 방문일 11-30 은 취소 3건(`41d5a357` · `4c7b536c` · `a6af5c51`)도 고쳐야 한다 | 위와 같음 |
| B | KOS 에 보고 | 앞단 두 결함: ① 목록 변환의 `dangerousNoDefault`(UNSPECIFIED 한 행이 목록 전체를 막음) ② 오류 안내가 `localizableString` 없는 예외에서 다시 죽음 | 서버가 `""` 을 그대로 받아 UNSPECIFIED 로 저장하는 것도 KOS 쪽 검증 부족이다 |

## DAY 재발 막기 후보

- **원인 코드**
  - `backend/day/emr/kos/writes.py:289` `_funnel_body` 가 `"category": f.category` 를 싣는다
  - `f.category` 는 `services/reservation_write_base.py:228-234` 에서 유입의 **FUNNEL_CATEGORY 외부 id**(뜻이 다른 값)를 찾는다. 그런데 `emr/kos/mapper.py:272-283` `funnel()` 이 `category_external_id=None` 으로 늘 비우므로 **언제나 `""`** 이 나간다
  - mapper 주석 「데모 `get-codes FUNNEL` 응답에 카테고리 칸이 없다」는 지금 실물과 다르다(15행 모두 `category:"FUNNEL"`)
- **실어야 할 것**
  - KOS 유입 객체의 `category` 는 「코드 종류」 enum 이다. 유입이면 늘 `"FUNNEL"` 이다
  - 두 길 중 하나: ⓐ get-codes 행의 `category` 를 동기화 때 그대로 남겨 다시 싣거나 ⓑ KOS 계약 상수 `"FUNNEL"` 을 싣는다
  - FUNNEL_CATEGORY(유입 분류)를 보내야 한다면 형제 칸 `funnelCategory`(앞단 모델에 있음)로 따로 싣는다. 이 칸의 쓰기 계약은 확인 안 됨
- **검사 후보**
  - `_funnel_body` 단위 테스트: `category` 가 KOS CodeCategory 허용 목록(빈 값 · `CODE_CATEGORY_UNSPECIFIED` 아님)
  - mapper fixture 에 `category` 를 넣은 contract test
- `writes.py` 가 같은 유입 본문을 쓰는 곳이 둘이라 둘 다 같은 함수로 고쳐진다. 둘 중 하나만 고치면 수정 쪽에서 재발한다
  - `reserve`(W3) · `update-reservation`(W4 `with_memo_funnel`)

## 이슈 · 코디가 확인할 것

- `d22f4e1f`(11-24) · `4c7b536c` · `a6af5c51`(11-28)를 만든 쪽은 **확인 안 됨**(dev outbox 에 없음 · 로컬 DB 는 보지 않음). 다만 빈 category 를 보내는 경로는 DAY `writes.py` 뿐이다.
- prod DAY 가 실제 지점 KOS 에 같은 본문을 보냈다면 그 지점 KOS 목록도 같은 방식으로 깨질 수 있다. prod 는 범위 밖이라 **확인 안 함**.
- 브리프 본문은 스크립트 위치를 `/private/tmp/day-probe-fix2/`, 지시서는 `/private/tmp/day-kos-ui-crash/` 로 적었다. 지시서를 따랐다(be-probe 스크립트 폴더는 읽기만 함).
