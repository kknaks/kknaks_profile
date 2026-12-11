# 리뷰 리포트 — day-room-memo-fix1 B / code (2026-12-10)

대상: 같은 워크트리의 미커밋 변경 `git diff 34da6cb4`(수정 26 · 새 파일 5) · Delivery CENTURION_DAY#362.
계약: DAY-SPEC-007 고침 24(+고침 1 · 2) · 000 ㉒ · ㉓(+고침 1) · `_RESUME` §2(시안 v2 승인 · 특이사항 (가) · OQ-D105 ⋮ 숨김 · OQ-D106 A+B).

## 판정: WARN (FAIL 0 · WARN 3)

서버 쪽 계약은 지켜졌다. 메모 API · 권한 · 낙관 잠금 · 응답 범위 · 특이사항 원천 · 생성 파일이 모두 맞다. 고객 차트 마크업 회귀도 없다.
WARN 은 세 가지다. JS 클릭 경로에 자동 시험이 없고, 1시간 회차의 단건 읽기에 상한이 없으며, `get-visitors` 목록 `memo` 를 dev 에서 확인하지 않은 채 그 전제 위에 설계했다.

## 검증 — 실행한 것

| 무엇 | 결과 |
|---|---|
| `./scripts/test.sh -q` 새 시험 4파일 + 고친 시험 5파일 + `test_customer_chart.py` + `emr/test_kos_keys*` + `web/test_reservation_detail_*screen` | **216 passed** |
| `node --test tests/*.test.mjs`(scripts/frontend · `day.js` 가 바뀌어 전체) | **234 passed** |
| `build.mjs --check`(CSS 재현) | 통과(day.css 재현) |
| `python -m scripts.devtools.sync_contracts`(생성 파일 검사 모드) | exit 0 — `sync_rows.py` · `sync_tables.py` = 도구 출력 그대로 |
| 워크트리 | 검사 전후 `git status` 같음(31줄) |

## 볼 것 1 — 화면 = 시안 v2: PASS(서버 마크업) · 실물 대조는 못 함

- 자리: `reservations_detail.html:236` `memo_summary()` 가 특이사항 줄(:230) 뒤, 「예약 정보」 섹션 앞에 있다(U-3b).
- 2열 순서: 담당자 · 예약 일시 / 지정원장 · 유입 경로 / 귀가희망시각 · 통역 / 희망시술(오른쪽 빈칸) / 동행이다. 동행은 `is-wide` 라 맨 아래 전체 폭이고, 그 뒤 예약메모 `is-tall` = 152px 이다(`app.css` `.day-res-dt__rows.is-two` · `.day-res-dt__mbox.is-tall`). 시안의 손 스타일은 모두 클래스로 옮겨졌다.
- 「기존 고객 메모」는 예약 범위에서 그리지 않는다(`customer_memos.html` reservation 갈래). 새 문구는 없다(「직원 메모」 · 「메모 추가」 · 「메모가 없어요」 = 차트 글자).
- 화면 시험 `test_reservation_detail_memo_screen.py`(14)가 자리 · 순서 · 152 · id 앞말 · 단계 7개를 지킨다.
- 시안 PNG(`design/shots/*-after.png`)와 실물 캡처 대조(B1)는 이번에 하지 않았다. fe-1 이슈 2 에 「pending」으로 남아 있다.

## 볼 것 2 — 고객 차트 회귀: 서버 PASS · JS 는 WARN-1

| 항목 | 확인 |
|---|---|
| 차트 마크업 | `memo_scope` 가 없으면 `chart` 이고 `pfx()` = `cc` 다. id(`cc-memo-summary` · `cc-memo-{id}` · `cc-memo-menu-{id}` · `cc-more-memos`) · 클래스 · 글자 · 「기존 고객 메모」가 그대로다. 더해진 것은 `data-cc-memos` 속성 하나뿐이다. `test_customer_chart.py` 가 통과했다 |
| 응답 | 헤더가 없으면 `#cc-toasts` OOB 그대로다(`customer_memo_reply.html` · `customer_memo_error.html`). `test_고객_차트_응답은_그대로` |
| CSS | 차트 칸은 `.cc-memos` 클래스를 갖지 않는다. 그래서 `:is(.cc-dialog, .cc-memos)` 로 넓힌 규칙이 차트에서 내는 결과는 전과 같다. `:is(.cc-layout, .cc-memos):has(...)` · `:is(.cc-summary, .cc-memos)` 도 차트 쪽은 같은 선택이다 |
| JS 위임 | `ccMemoClick`(`day.js:6936`)은 옛 분기 넷(메모 summary · `ccMemoOpen` · `cc-memo-body` · `cc-memo-toggle`)을 같은 조건 · 같은 순서로 옮긴 것이다. 차트에서는 `root` 를 host 로 넘기고, photo-viewer 검사 뒤 · 일반 summary 분기 앞에서 부른다. 메모 칸에는 `data-cc-disclosure-body` · `data-cc-pop` 이 없어서, 앞서 부른다고 해서 가로채는 분기가 없다. `[data-cc-pop-close]` 는 메모 칸 안일 때만 가져가고, 그 밖은 원래 분기가 처리한다. toggle(:7303) · oobBeforeSwap(:7657)도 `#cc-memo-summary` → `[data-cc-memos]` 로 바뀌었는데, 차트 칸이 같은 속성을 가지므로 같은 요소를 고른다 |
| 겹쳐 열기 | id 앞말이 rd / cc 로 갈리고 토스트도 `#day-toasts` / `#cc-toasts` 로 갈린다. 차트 칸에는 `hx-headers` 가 없다. 실제 DB 시험 `test_reservation_detail_memo.py` 가 겹친 응답이 섞이지 않는지 확인한다 |

## 볼 것 3 — 쓰기 API: PASS

- 경로 · form 칸 허용 목록 · `writable_session` · `sessions.grants`(admin) · `change_memo` 낙관 잠금 · 오류 헤더(`X-Day-Customer-Memo-Error`)에는 손대지 않았다(`routers/customers.py:585~`).
- `X-Day-Memo-Scope` 는 `_memo_scope`(:92)에서 `"reservation"` 과 정확히 같을 때만 쓴다. 바뀌는 것은 응답 템플릿 갈래(OOB 대상 · 토스트 자리)뿐이다.
- **헤더를 위조해도 해가 없다.** 권한 · 쓰기 · 읽기 범위가 바뀌지 않는다. 바뀌는 것은 자기 화면에 떨어질 OOB 대상뿐이고, 대상이 없으면 아무 일도 없다.
- 노출: 메모를 읽는 데 필요한 조건은 활성 직원(`require_active_staff`)이다. 예약 상세 권한은 이보다 좁으므로 새로 메모를 보게 되는 사람은 없다.

## 볼 것 4 — OQ-D104(fe-2): PASS

- 미룸: `resDetailRun`(:3146~)은 `refresh` 요청이고 `dialog[data-day-res-detail] [data-cc-memo-detail][open]` 이 있으면 요청을 남겨 두고 돌아간다. 다른 방문 열기(`refresh:false`)는 막지 않는다.
- 닫힘 뒤 한 번: 아래 셋이 `runtime.defer("res-detail-memo")` 하나로 합쳐진다.
  - toggle 캡처(:3184~)
  - 저장 OOB 교체(`htmx:oobAfterSwap` · :3199~)
  - 팝오버 닫힘(`day:pop-closed`)
- jsdom 시험 3건이 있다. fe-2 에서 가드를 빼면 2건이 실패한다는 것을 확인했다.
- **칸이 열린 채 모달이 닫힐 때**: 닫힌 dialog 는 DOM 에 남고, `resDetailWant`(refresh:true · 그 방문)도 남는다. 그래도 새지 않는다. 이유는 셋이다.
  - 다음 `resDetailRun` 은 같은 가드에 걸리거나, `dialog[...][open]` 이 없어 visitId 검사(:3158)에서 돌아간다.
  - 새 상세 열기(`resOpenDetail`)는 `resDetailWant` 를 덮어쓰고, `#modal-root` 를 갈아 옛 dialog 를 없앤다.
  - `htmx:beforeSwap`(:3243~)은 닫힌 dialog 가 시작한 GET 을 끼우지 않는다.
  - 옛 요청이 남는 것은 무해하다. 정리 코드는 없고 시험도 없다(정보).
- 정보: 메모 쓰기가 거절되면(409 · 403 · 404 · 422) `resWriteRefused`(:3536)가 `elt` 를 예약 모달 안으로 보고 `resRefreshDetail` 을 부른다. 메모 칸이 열려 있으면 미뤄지고, 닫힌 뒤 모달을 한 번 다시 받는다. 입력은 잃지 않고 목록은 최신이 되니 동작은 괜찮다. 다만 보고서에 적혀 있지 않고 시험도 없다.

## 볼 것 5 — 특이사항 원천: PASS(코드) · WARN-2 · WARN-3

- **B**: 일정 경로에서 `customer_notes` 가 빠졌다(`mapper.py` · `NormalizedCustomerData` · `_customer_values` · 생성 `CUSTOMER` 칸). 그래서 처음 만들 때도 쓰지 않는다. `test_일정_동기화는_처음_만들_때도_…` · `test_…빈_일정_사본이_덮지_않는다` 가 있다.
  - `fetch_ext_history`(`ext_reads.py:134`)는 고객 상세를 visitor 로 쓴다. 이제 `mapper.customer` 가 memo 를 읽지 않으므로 그 길로도 쓰지 않는다.
  - mypy 0 이니 `NormalizedCustomerData.customer_notes` 를 남은 곳에서 읽는 데는 없다.
  - `customer_notes` 를 쓰는 곳은 `mapper_kos_keys.py:478` 하나만 남았다.
- **A**: `customer_row` `extra.put("customer_notes","memo",text)` 다. 목록 장에 키가 없으면 건드리지 않고(be-3), 빈 값은 None 이 된다. ext 단건(`ext_sync._save_customer` → `apply_kos_keys(found.extra)`)도 같은 원천을 쓴다. Issue 의 「확인 안 됨」은 「쓴다 · 원천 규칙과 같다」로 닫힌다.
- **A2**: `apply_today_customers`(`emr_kos_keys.py` · `run_hospital` 에서 부름)의 흐름은 다음과 같다.
  1. 목록 장(상한 그대로) → `seen`
  2. `today_schedule_customers`(:242 · 병원 현지 오늘 · 지운 방문 뺌 · `ExternalRef` customer · distinct) − `seen`
  3. `fetch_ext_customer` 를 한 명씩, 순서대로 부른다(:265~)

  중복 읽기는 없다. 실패 격리는 `EmrError` · `TimeoutError` 를 셈만 하고 다음 고객으로 넘어간다(:279). 고객마다 따로 세션을 열고 commit 한다. KOS 호출 수 = 목록 장 수 + (오늘 일정 고객 − 장에 나온 고객)이다. 시험은 `test_1시간_회차는_목록_장에_없는_…` · `…한_명이_실패해도_…` · `test_오늘_밖_…` 이다.
- 생성 파일: 도구(`sync_contracts.py` SPECS)를 고친 뒤 `--write` 로 다시 만들었다. 검사 모드 exit 0 이다.
- 기존 일정 사본 값 4명: 코드로는 정리하지 않는다. 그 고객이 오늘 일정이나 오늘 방문에 드는 날의 회차, 또는 배포 뒤 `--stage kos_keys` 수동 백필이 고객 상세 값으로 맞춘다(목록에 `memo` 가 ""이면 None 으로 지움). 그때까지는 옛 사본 글이 「특이사항」에 보인다.

### WARN-2 — 오늘 일정 고객 단건 읽기에 상한이 없다 · 회차 예산 295초 안에 끝나는지 실측이 없다

- 근거: 계약은 「상한 · 페이지는 지금 회차 관례 — 새 고정 한도 없음(**필요하면 구현 때 확인 · Issue 에 기록**)」이다(#362 [특이사항 원천 — A]). 그런데 be-3 은 데모 ≈ 16 이라는 추정만 있고 실측 · 기록이 없다.
- 경로: `run_job("kos_keys")` 의 상한은 `run_budget` = `sync_menu_lock_ttl_seconds`(300) − 5 = **295초**이고, 병원 설정 · 목록 장 · 단건 읽기 전부를 덮는다. 단건은 순서대로 부르고 호출마다 KOS 클라이언트 timeout 을 그대로 쓴다.
- 문제: 큰 지점이 아침 회차에 오늘 예약 고객 100명 이상을 만나거나 KOS 가 느리면, 예산을 넘겨 `asyncio.timeout` 이 회차를 끊는다. 그때까지 commit 한 고객은 남는다. 그러나 `out["customers"]`(`details.read/failed`)가 남지 않고, 남은 고객은 다음 시간으로 밀린다. 고객 순서가 외부 id 정렬이라 **같은 앞쪽 고객만 매시간 읽힐 수 있다**.
- 권고: dev 1시간 회차에서 `details.read` · `failed` · 걸린 시간을 한 번 기록해 Issue 에 남긴다. 명동점처럼 큰 지점의 오늘 예약 고객 수와 견줘, 상한이나 동시성이 필요한지 그때 판단한다.

### WARN-3 — `get-visitors` 목록 `memo` 가 dev 에서 확인되지 않음 → 확인 전에는 「오늘 방문 고객」의 특이사항이 조용히 비어 있을 수 있다

- 근거: Issue B4 ① 「구현 전 `get-visitors` 목록 응답에 `memo` 값이 실제 실리는지 실측 — **안 실리면 멈추고 보고**」. be-3 은 레포 밖 HAR 로만 확인했다(「실물(dev) 미확인 — 코디 확인 필요」).
- 조용히 통과하는 경로: 목록에 `memo` 키가 없으면 `extra.put` 은 건드리지 않는다. 그 고객은 `seen` 에 들어가 단건 읽기에서도 **빠진다**. 그래서 오늘 방문 고객(목록 장에 나온 고객)의 특이사항은 갱신되지 않는다. 일정 경로도 더는 쓰지 않으므로 원천이 하나도 남지 않는다. 시험은 모두 고정본(키 있음)이라 초록이다.
- 권고: 배포 전 dev 에서 목록 응답의 `memo` 칸이 있는지만 확인한다(값 말고 칸 · 길이). 없으면 `seen` 을 「memo 를 받은 고객」으로 좁히는 등 설계를 다시 정해야 한다.

## 볼 것 6 — 정형 검증 source-map: PASS

`source-map.json` diff 는 다음뿐이다.
- `source_commit` 7d00fdd5 → 34da6cb4(A 커밋)
- `mapper_kos_keys.py` 해시 두 종류(storage digest · source_sha256)
- overlay 를 A 의 세 파일에서 `mapper_kos_keys.py` 하나로 바꿈
- `evaluation_sha256`(formal) · `evidence_sha256`

함수 목록 · 모델 · 다른 해시는 바뀌지 않았다. AST 차이가 `customer_row` 의 고객 칸 한 문장(시술 · 차트 행 아님)이라는 be-3 §4 판단과 맞는다. 다만 overlay 가 미커밋 파일 해시이므로, **커밋 전에 `mapper_kos_keys.py` 를 다시 고치면 다시 돌려야 한다**(be-3 도 같은 말).

## 볼 것 7 — 조용히 통과하는 자리

### WARN-1 — JS 클릭 경로(차트 리팩터 · 예약 모달 메모)에 자동 시험이 0건

- `ccMemoClick` 으로 옮긴 차트 메모 클릭 · [메모 추가] 잠금 · ⋮ · 본문 펼침 · [더 보기], 그리고 예약 모달의 같은 동작을 jsdom 시험이 하나도 다루지 않는다(`grep cc-memo scripts/frontend/tests` → `res-detail-memo.test.mjs` 의 미룸 시험뿐). 서버 시험은 마크업만 본다.
- 차트 쪽은 위에서 코드로 대조해 같다고 판단했다. 그래도 분기 순서가 바뀌었으니 실물 확인 없이는 증거가 없다.
- 계약 B2 · B3 이 실물 1회를 요구하는데 fe-1 이 「pending」으로 남겼다. **PR 전에 로컬 실물 1회**가 필요하다. 할 일은 다음과 같다.
  - 차트: 추가 · ⋮ 수정 · 삭제 · 별표 · 더 보기 · 토스트
  - 예약 모달: 같은 동작 + [메모 추가] 열린 동안 ⋮ 숨김
  - 겹쳐 열기

### 정보

- 겹쳐 연 고객 차트에서 쓴 메모는 예약 모달 칸에 다음 다시 그리기 전까지 반영되지 않는다(fe-1 이슈 1 · 알려진 것 · id 는 섞이지 않음).
- 앱 JSON 경로(`routers/api/reservations.py:105`)도 `detail_view` 를 거쳐 조회 2번(메모 · 직원 이름)을 더 한다. 응답에는 싣지 않는다(`from_internal` 은 `detail` 만 씀). N+1 은 아니다.
- 회차 결과 키 `customers` 모양이 바뀌었다(`details` 추가). 이 키를 읽는 운영 쿼리가 있는지는 확인하지 않았다.

## 직원이 실물에서 만날 자리

1. 예약 상세 모달이 길어진다. 직원 메모 블록과 예약메모 152px 때문이고, 900 높이 노트북에서 스크롤이 늘어난다(design-1 ≈ +256px).
2. 메모를 쓰는 동안에는 모달이 다시 그려지지 않는다. 다른 직원이 바꾼 단계 · 결제 상태는 칸을 닫은 뒤 한 번에 바뀐다.
3. 고객 차트를 겹쳐 열고 메모를 쓴 뒤 닫으면, 예약 모달 메모 목록은 잠시 옛것이다.
4. **특이사항이 바로 바뀌지 않는다.** KOS 고객 상세에서 고친 메모는 오늘 방문 · 오늘 일정 고객이면 최대 1시간 뒤에 보인다. 내일 이후 예약 고객은 그날이 되거나 수동 백필해야 보인다. 일정 화면(일정 메모)에서만 고친 글은 더는 「특이사항」으로 오지 않는다.
5. 배포 직후 기존 일정 사본으로 채워졌던 고객(4명)은 백필 전까지 옛 글이 보인다.
6. (WARN-3 이 맞으면) 오늘 방문 고객의 특이사항이 끝내 비어 있을 수 있다. 직원 눈에는 「특이사항 줄이 안 나온다」로 보인다.
7. (WARN-2) 큰 지점에서는 특이사항이 1시간 안에 다 들어오지 않을 수 있다.

## 참고(기존 부채 · 무관)

- 이번 범위에서 새로 찾은 기존 부채는 없다.
