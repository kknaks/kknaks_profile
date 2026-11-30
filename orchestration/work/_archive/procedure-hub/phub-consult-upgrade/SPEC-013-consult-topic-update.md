# SPEC-013 상담 상태 = 주제 목록 한 벌 · 판단은 1차 LLM (0.1.3 · 2026-11-28 · 검수 `review-spec-013.md` · 재검수 `review-spec-013-r2.md` · WP-4 1 회 `wp4-report.md` 반영)

> **요약**
> 1. **1차 출력**은 이번 말까지 반영한 주제 목록 전체다: `{"topics":[{id, site[], concern[], effect[], procedure[], product[], country, exclude[]}], "current", "subjects":[], "kinds":[], "out", "out_names":[], "fetch":{…}}`.
> 2. **걷어 낼 것**은 리포트 §2 판단 48 줄(뜻 27 · 데이터 21)이다. 처분은 **지움 15 · 남김 10 · 1차 몫 23** 이다. 뜻 27 은 지움 7 · 1차 몫 20 이고 앱에 남는 것은 0 이다. 셈에서 뺀 10 줄까지 58 줄 전부를 처분했다.
> 3. **앱 줄 수**는 상태 판단 쪽 약 1,850 줄 → **약 470 줄**을 예상한다(`topics.py` 726 · `state.py` 209 · `verify.py` 321 · `site_filter.py` 56 · `turn_kind.py` 70 · `turn.py` 상태 쪽 약 467). 앱에 남는 데이터 규칙은 11 개다(D1 ~ D11).
> 4. **1차 프롬프트** `pick.rules` 는 **28 줄 → 18 줄**이다. 역할 · 출력 꼴 2 줄 + 상태 원칙 8 줄(새 3 ~ 9 · 5-1) + 문장을 옮기는 `kinds` · `out` · `fetch` 8 줄(§2-3 치환)이다. 상태 쪽 말 꼴 지시는 0 이고, kinds · fetch 쪽 예시는 SPEC-011 계약으로 남긴다. 3차 프롬프트는 옛 표지를 읽는 14 줄을 처분한다(§3-5).
> 5. **새 시나리오**는 **7 개(21 말 × 3 = 63 턴)** 다. 기존 192 턴과 합쳐 255 턴을 잰다. 정답은 기존 채점 키로만 쓴다. 멈춤 기준은 「after6 대비 코드 탓 하락 0 + 새 시나리오 통과율 기록 · 같은 코드 탓 줄이 두 회차 이어 남으면 멈춤」 이다.

**0.1.3 바뀐 것**(WP-4 1 회 192 턴 99.3% → 90.4% · 코드 탓 58 칸 · 사용자 결정 11-28 「상담 실장 · 주제 · 궁금증」 → §0 결정 6):
- §2-2 새 1 · 4 · 5 를 고쳐 썼다. 1차의 역할은 「이해」 단계가 아니라 **명동점 상담 실장**이고, 주제 목록은 **상담 메모**다(새 1).
- 주제를 **손님이 풀고 싶은 고민 하나(부위 + 고민 · 바람)** 로 정의했다. 시술 · 제품 · 효과 · 국가 · 뺌은 그 고민을 풀 조건이다(새 4 · 칸과 셈 문장은 그대로).
- 메모가 바뀌는 때를 정의로 적었다: 새 고민 = 새 주제 · 같은 고민 안 조건 바뀜 = 그 주제 고침 · 앞 고민으로 돌아옴 = 그 주제 current · 안 바뀐 것 그대로(새 5).
- 줄 **5-1(궁금증)** 을 더했다. 궁금증은 이번 답의 질문(`subjects` · `kinds`)이라 메모를 바꾸지 않고, 받겠다고 하면 그때 메모에 넣는다. 번호는 지금 `20-1` 꼴을 따라 6 ~ 17 을 그대로 둔다.
- 줄 수 **17 → 18**(새 1 ~ 11 · 5-1 + fetch 6). 말 꼴 예시 · 낱말 목록은 0 줄이다(정의만). 출력 꼴 · 셈 문장 · 6 ~ 17 · §1 · §3 ~ §7 은 그대로다. §6 측정 · 멈춤도 그대로이고, 다음 측정이 **2 회차**다(같은 코드 탓 줄이 1 · 2 회차 이어 남으면 멈춤).
- 겨냥한 실패 꼴(`wp4-report.md` §4): 4-1 정보 질문이 주제 칸을 바꿈 → 새 5-1 · 4-2 앞 주제로 안 돌아감 → 새 5 · 4-3 앞 주제를 덮거나 두 고민을 한 주제로 묶음 → 새 4 · 5. 앱 코드 · 데이터 규칙(D1 ~ D11)은 바꾸지 않는다.

**0.1.2 바뀐 것**(재검수 FAIL · 새 P1 3 · P2 6 → 부록 A 아래쪽):
- 3차 R12 는 지우지 않고 고친다. `excluded` 문장을 남긴다(P1-A).
- 객체 diff 를 읽던 `turn.py:506` · `:514` · `:1211-1213` · `:1248` 을 데이터로 처분했다(§3-3 · P1-B).
- WP-2 끝 조건을 「새 코드로 S03 1 회 → `score.py` 판정 na · 오류 0」 으로 바꿨다(P1-C).
- P2-1 · 3 · 4 · 5 를 고쳤고, P2-2 · 6 은 §6-1 기록 칸으로 넘겼다.

**0.1.1 바뀐 것**(검수 FAIL · P1 9 · P2 8 → 부록 A):
- 1차 프롬프트 새 4 의 셈 문장을 실제 셈대로 고쳤다. 시술 · 제품은 한 고르기(합집합)다(P1-1).
- 옮기는 문장 안 지운 칸 이름을 치환 표로 바꿨다(§2-3). 맨 위 대상 칸 이름은 `about` → `subjects` 다(`fetch.about` 과 겹침 · P1-2).
- 없어지는 1차 칸의 소비처 표(§3-4)를 더했다. `talk` 는 1차 출력 칸만 보는 데이터 판정 D11 로 대신한다(P1-3).
- 객체 쓰는 곳 grep 을 넓혀 다시 셌다. 142 줄 · 14 파일이고, 객체 대신 매 턴 주제 칸에서 짓는 「주제 보기」 로 바꾼다. BK5 확인 물음은 지운다(P1-4).
- 3차 프롬프트 줄 처분 표(§3-5)를 더했다(P1-5).
- D4 갱신 대상 · D7 셈법 · 다음 턴 `(n)` · 장부 `items` 를 정했다(P1-6).
- 장부 `consult.topics[]` 꼴을 지키고 `score.py` 0 줄 변경으로 했다(P1-7).
- 새 시나리오 정답을 기존 키로 바꿨다. S16 순환 정답은 데이터 정답으로 바꿨다(P1-8).
- 멈춤 기준의 가름법 · 끝나는 꼴을 정했다(P1-9).
- P2-1 · 5 · 6 · 8 을 고쳤고, P2-2 · 3 · 4 · 7 은 §7 · §8 기록 칸으로 넘겼다.

근거 문서와 줄 표기:
- 조사 리포트 `research-consult-structure.md`(이하 「리포트」)
- 앱 코드 `/Users/kknaks/git/clinic_chat` main `a21c888`(줄 = 그 커밋)
- 앞 스펙 `$P/SPEC-010-consult-myeongdong.md` · `$P/SPEC-012-consult-quality.md`(`$P = orchestration/work/_archive/procedure-hub/phub-consult-demo`)
- 결정 `_RESUME.md` §2(2026-11-28)

## 0. 정해진 것(다시 묻지 않음 · `_RESUME.md` §2)

| # | 결정 |
|---:|---|
| 1 | 판단은 1차 소넷이 한다. 손님이 더하는지 · 바꾸는지 · 빼는지 · 묻기만 하는지 · 다른 주제로 가는지 모두 1차가 정한다. 앱은 뜻을 해석하지 않는다 |
| 2 | 상태는 주제 목록 한 벌이다. 주제 = 칸 묶음 + 지금 주제 표시. 1차가 매 턴 **바뀐 주제 목록 전체**를 낸다 |
| 3 | 앱은 데이터만 확인한다: 코드가 있나 · 명동점 진료항목이 몇 개인가 · 0 이면 앞 목록 + 까닭 |
| 4 | 최대한 가볍게 한다. 앱 규칙 · 상태 · 프롬프트 줄을 줄이고, 새 규칙 · 새 칸으로 막지 않는다 |
| 5 | 품질 판은 그대로 둔다(22 기준 · 13 시나리오 × 3 · gold `8f65957f` · 같은 정답표 · 채점 0.6 · 기준선 after6 99.3%). 비용은 기록만 한다(새 고정 한도 0) |
| 6 | (11-28 · 0.1.3) 1차는 부품(「이해」 단계)이 아니라 **명동점 상담 실장**이다. 손님이 받을 진료항목을 같이 찾아 가고, 주제 목록 = **상담 메모**다. **주제 = 손님이 풀고 싶은 고민 하나(부위 + 고민 · 바람)** 이고, 시술 · 제품 · 효과 · 국가 · 뺌은 그 고민을 무엇으로 풀지 고르는 조건이다. **시술 · 원리 · 부작용 · 가격 같은 궁금증 = 이번 답의 질문**(`subjects` · `kinds`)이라 메모는 안 바뀌고, 받겠다고 하면 그때 메모에 넣는다. 규칙이 아니라 정의로 쓴다 |

---

## 1. 한 턴 흐름(새)

| 단계 | 하는 일 | 지금(대체되는 것) |
|---|---|---|
| ① 1차 입력 | 아래 §1-1 꼴: 대화 · 주제 목록 · 이번 말 안 명동점 이름 · 누른 것 · 이번 말 | `understand.turn_message`(`understand.py:137-209`) — 「# 지금 객체」 · 이름만 든 주제 줄 |
| ② 1차 호출 | `claude -p` 소넷 한 번(같은 인자 · `understand.py:39-67`) | 그대로 |
| ③ 출력 받기 | §1-2 꼴 검증. 앱 데이터 규칙 D1 ~ D5 · D11 말만 턴(§4) | `verify.verify`(`verify.py:163-321`) · `turn.py:549-622` 대상 고침 · `kind` |
| ④ 셈 · 0 처리 | 주제마다 `detect.items`(그대로 · 칸 안 = 또는 · 칸끼리 = 그리고 · 시술 · 제품은 한 고르기 `detect.py:326` · `:353-373`)를 센다. 0 · 0 인 값은 D7 | `topics.decide` · `_deepen` · `split_decide`(`topics.py:261-722`) |
| ⑤ 목록 · 점 | 지금 주제 목록 → 화면 `items`. 점 = 주제 부위 + 고민의 허브 부위(D9) | `iv_mod.topics_view` · `_add_sites`(`turn.py:944-960`) 그대로 |
| ⑥ 2차 | `subjects` · `kinds` · `fetch` · 지금 주제 부위로 자료를 읽는다(`mr_mod.build_walk` · SPEC-011 그대로). D11 말만 턴이면 부르지 않는다(지금 `talk` 와 같음) | 입력이 `acc.targets` · `acc.sites` → `subjects` · 지금 주제 `site`(§3-4) |
| ⑦ 3차 | 메시지에 주제 블록(`kos_block` 조건 줄)과 `zero` 표지를 싣는다 · 「## 상담 상태」 는 지움 · 3차 프롬프트 14 줄 처분(§3-5) | `material.consult_view`(`material.py:393-400`) 지움 · `kos_block.py:259-268` 표지 |

### 1-1. 1차 입력 꼴

```text
# 대화 지금까지
1. 손님: …
   → 이번 답 대상: 이름(table:code), …(그 턴 `subjects` · 지금 「→ 고른 대상」 자리) · 상담사가 물은 선택지: 1) …
   앞 답 요약: …(가까운 n 턴 · 지금 그대로)
   보여 준 리스트: …(지금 그대로)
# 주제
t3 [지금] 부위=볼(site:SITE-051), 이마(site:SITE-014) | 고민=볼처짐(concern:CON-024) | 효과=피부 타이트닝(effect:EFF-021) | 제품=울쎄라(product:PRD-400) (5)
t2 부위=사각턱(site:SITE-076) | 고민=사각턱(concern:CON-161) (8)
   0 인 값: 보톡스(procedure:PRC-001)        ← D7 `zero.values` 가 있을 때만
   (0 · 앞 목록 5 보임)                       ← D7 `zero.held` 일 때 (n) 자리
# 이번 말 안 명동점 이름
울쎄라피 프라임 …                            ← D6 · 있을 때만
# 누른 것
26-USPP-300SHOT …                            ← 화면에서 누른 진료항목 · 고민(지금 `viewing` · `viewed`) · 있을 때만
# 이번 말
…
```

- 지금과 달라지는 점은 셋이다:
  - 「# 지금 객체」 블록을 지운다(`understand.py:174-201`).
  - 주제 줄이 이름만 → **이름(table:code)** 으로 바뀐다(1차가 그대로 다시 내야 해서).
  - 이름 일치 · 누른 것 줄을 더한다(앱이 하던 #17 · #19 · `_viewing` 판단을 입력 사실로 넘김).
- 주제 줄 수 한도는 지금 `chat_topic_max` 그대로다(`topics.visible_prev`).

### 1-2. 1차 출력 꼴(칸 단위)

```json
{"topics":[{"id":"t3","site":["site:SITE-051"],"concern":["concern:CON-024"],"effect":[],"procedure":["procedure:PRC-001"],"product":["product:PRD-400"],"country":null,"exclude":[]}],
 "current":"t3","subjects":["procedure:PRC-001"],"kinds":[],"out":false,"out_names":[],
 "fetch":{"about":"subjects","kinds":[],"scope":"branch","lineup":"none"}}
```

| 칸 | 꼴 | 뜻 | 지금 칸 |
|---|---|---|---|
| `topics[]` | 주제마다 `{id, site, concern, effect, procedure, product, country, exclude}` | 이번 말까지 반영한 **주제 목록 전체**. 안 바뀐 주제도 그대로 다시 낸다 | `targets` · `sites` · `withdraw` · `exclude` · `pairs` · `country` 를 대체 |
| `topics[].id` | 있던 주제 = 그 id · 새 주제 = `"n1"`, `"n2"` … | 앱이 새 id 를 매긴다(D4 · `current:"n1"` 도 그 새 id 로 바뀜) | `topic.to` |
| `site` · `concern` · `effect` | `"table:code"` 목록 | 칸 안 = 또는 | 주제 `conditions` 같은 칸 |
| `procedure` | `"procedure:…"` · `"modality:…"` · `"procedure_case:…"` 목록 | 시술 칸(계열 · 케이스 포함) · 제품 칸과 합쳐 한 고르기(또는) | 같음 |
| `product` | `"product:…"` 목록 | 시술 칸과 합쳐 한 고르기 · 한쪽이 다른 쪽을 품으면 좁은 쪽(`detect.py:353-373`) | 같음 |
| `country` | `"KR"` · `"수입"` · `null` | — | `country` |
| `exclude` | 시술 · 계열 · 케이스 · 제품 `"table:code"` | 그 값의 진료항목을 뺀다 | `exclude` |
| `current` | 위 `id` 하나 | 이번 말 뒤 손님이 보는 주제 | `topic.move` · `to` |
| `subjects` | `"table:code"` 목록 | 이번 답에서 설명할 대상(2차 자료 대상 · 없으면 `[]`) | `targets`(자료 쪽 쓰임) · follow(§3-4) |
| `kinds` · `out` · `out_names` · `fetch` | 지금 꼴 그대로 · `fetch.about` 값 `"targets"` 만 `"subjects"` 로(§2-3) | 정보 종류 · 밖 물음 · 가져오기 계획 | 그대로(SPEC-011) |

없어지는 칸: `targets` · `kind` · `sites` · `withdraw` · `pairs` · `topic` · `targets[].sure`. 읽던 곳 전수와 대체는 §3-4.

---

## 2. 1차 프롬프트 새 판(`prompts/consult.json` `pick.rules`)

### 2-1. 지금 28 줄의 처분

| 지금 줄(`pick.rules` 차례) | 처분 | 까닭 |
|---|---|---|
| 1 역할 | **고침** → 새 1 | 출력이 주제 목록 전체로 바뀜 |
| 2 출력 꼴 | **고침** → 새 2 | §1-2 |
| 3 「규칙」 머리 | 남김 → 새 3 | — |
| 4 (규칙 1) targets = 이번 말 대상 · 목록 코드만 | **고침** → 새 7 | 「이번 말의 대상」 을 지우고 코드 원칙만 남김(리포트 §6-1 원인) |
| 5 (규칙 2) 뜻으로 읽기 | 남김(줄임) → 새 8 | — |
| 6 (규칙 3) 좁은 고민 고름 · 고민 짐작 금지 | 지움 | 1차 판단(결정 1) |
| 7 (규칙 4) 같은 이름은 가장 넓은 것 | 지움 | 앱 D3(데이터)이 그대로 함 |
| 8 (규칙 5) 글자만 같은 것 금지 | 남김 → 새 8 에 합침 | — |
| 9 (규칙 6) kind new/follow/talk | 지움 | 칸 없음(`subjects` · 주제 목록 · D11 이 대신) |
| 10 (규칙 7) sites | 지움 | 부위는 주제 칸 |
| 11 (규칙 8) withdraw | 지움 | 주제 목록에서 빼면 됨 |
| 12 (규칙 9) 선택지 답 · 리스트 차례 | 지움 | 대화 블록에 선택지 · 리스트가 이미 있음(1차 판단) |
| 13 (규칙 10) sure | 지움 | 칸 없음 |
| 14 (규칙 11) kinds(+ 가 · 나 · 다) | 남김 → 새 10 | 정보 종류 계약(SPEC-012 HK2) · 상태 판단 아님 · 치환 §2-3 |
| 15 (규칙 12) out · out_names | 남김 → 새 11 | 치환 §2-3(「kind = new」 구절) |
| 16 (규칙 13) 효과 표 · 케이스는 이름 그대로일 때만 | 지움 | 1차 판단 |
| 17 (규칙 14) country | 지움 → 새 4 칸 정의에 합침 | — |
| 18 (규칙 15) topic move 다섯 값 | 지움 | 말 꼴 갈래(continue · undo · widen …) · 주제 목록이 대신 |
| 19 (규칙 16) 「같이」 만 묻는 말 = talk | 지움 | 말 꼴별 지시 |
| 20 (규칙 17) exclude 와 바로잡기 가름 | 지움 → 새 4 칸 정의만 | 말 꼴별 지시 |
| 21 (규칙 18) 「그게 뭐야」 = 조건 안 바꿈 | 지움 → 새 5-1 정의(0.1.3) | 말 꼴별 지시는 지움 · 「궁금증 = 질문 · 메모 안 바뀜」 정의로만 둠 |
| 22 (규칙 19) pairs | 지움 | 주제 목록이 부위마다 주제를 직접 냄 |
| 23 ~ 28 (규칙 20 · 20-1 ~ 20-5) fetch | **그대로(칸 이름 · 번호만 치환 §2-3)** → 새 12 ~ 17 | SPEC-011 가져오기 계약 · 이 SPEC 밖(상태 판단 아님) |

### 2-2. 새 문구 전문(1 ~ 9 · 5-1 새 · 10 ~ 17 은 지금 문장에 §2-3 치환만 · 0.1.3 에 1 · 4 · 5 고침 · 5-1 더함)

```text
1. 너는 명동점 상담 실장이다. 손님이 받을 명동점 진료항목을 손님과 같이 찾아 간다. 매 턴 대화 · 상담 메모(# 주제) · 이번 말을 읽고, 이번 말까지 반영한 상담 메모 전체를 JSON 객체 하나로만 답한다. 설명 · 코드 울타리 · 다른 글을 쓰지 않는다.
2. 출력 꼴: {"topics":[{"id":"t1","site":[],"concern":[],"effect":[],"procedure":[],"product":[],"country":null,"exclude":[]}],"current":"t1","subjects":[],"kinds":[],"out":false,"out_names":[],"fetch":{"about":"subjects","kinds":[],"scope":"branch","lineup":"none"}}
3. 규칙
4. 주제 = 손님이 풀고 싶은 고민 하나(부위 + 고민 · 바람)다. 시술 · 제품 · 효과 · 국가 · 뺌은 그 고민을 무엇으로 풀지 고르는 조건이다. 칸: site(부위) · concern(고민) · effect(효과) · procedure(시술 · 계열 · 케이스) · product(제품) · country("KR" · "수입" · null) · exclude(빼 달라는 시술 · 계열 · 케이스 · 제품). 앱은 칸 안 값은 「또는」, 부위 · 고민 · 효과 · 국가 칸끼리는 「그리고」 로 명동점 진료항목을 센다. 시술 · 제품 칸은 합쳐 한 고르기(「또는」)로 세고, 한쪽이 다른 쪽을 품으면 좁은 쪽으로 센다. 뺌 값의 진료항목은 뺀다.
5. 상담 메모 = 손님이 받고 싶어 하는 것이다. 새 고민(다른 부위의 바람)은 새 주제로 둔다. 같은 고민 안에서 조건이 바뀌면 그 주제를 고친다. 앞 고민으로 돌아오면 그 주제를 current 로 둔다. 바뀌지 않은 주제 · 칸은 그대로 다시 낸다. 손님이 하지 않은 말로 칸을 채우지 않는다.
5-1. 시술 · 원리 · 부작용 · 가격 같은 궁금증은 이번 답의 질문이다. subjects · kinds 에 담고 상담 메모는 바꾸지 않는다. 손님이 그것을 받겠다고 하면 그때 메모에 넣는다.
6. 있던 주제는 # 주제 의 id 를 그대로 쓰고, 새 주제는 "n1", "n2" … 로 둔다. current = 이번 말 뒤 손님이 보고 있는 주제의 id.
7. 값은 아래 목록에 있는 것만 "table:code" 로 쓴다. 목록에 없으면 넣지 않는다 — 코드를 지어내지 않는다.
8. 글자가 아니라 뜻으로 읽는다(조사 · 어순 · 줄임 · 오타 · 자기 말 · 괄호 안 (= …) 다른 이름). 글자만 같고 뜻이 다른 것은 고르지 않는다.
9. # 주제 의 (n) 은 그 주제로 센 명동점 진료항목 수, 「0 인 값」 은 그 값으로는 명동점 진료항목이 없다는 앱의 셈이다 · # 이번 말 안 명동점 이름 · # 누른 것 은 화면 사실이다. 판단 재료로 쓴다.
10. subjects = 이번 답에서 설명할 대상 "table:code"(없으면 []). kinds = (지금 규칙 11 문장 · §2-3 치환)
11. (지금 규칙 12 문장 · §2-3 치환)
12 ~ 17. (지금 규칙 20 · 20-1 ~ 20-5 · §2-3 치환)
```

- 줄 수: **28 → 18**(새 1 ~ 11 · 5-1 + fetch 6 · 0.1.2 의 17 에서 5-1 한 줄 더함).
- 상태 쪽(새 1 ~ 9 · 5-1) 말 꼴 지시 · 표지 낱말 · 부호 판정은 0 이다. kinds · fetch 쪽(새 10 · 12 ~ 17)의 말 예시(「원리 → overview」 · 「다른 병원」 등)는 SPEC-011 계약 문장이라 남긴다(§8 밖).
- 새 10 ~ 17 은 지금 문장을 옮기고 아래 치환만 한다(문구를 새로 짓지 않음).

### 2-3. 옮기는 문장 치환 표

| 새 줄(← 지금) | 지금 구절 | 바꿈 |
|---|---|---|
| 10(← 규칙 11) | 「kinds = …」 머리 | 앞에 「subjects = 이번 답에서 설명할 대상 "table:code"(없으면 []).」 한 문장(새 10 머리) |
| 11(← 규칙 12) | 「… 받을 수 있는지 묻는 것도 out = true · kind = new 다(되묻지 않는다)」 | 「· kind = new」 지움 → 「out = true 다(되묻지 않는다)」 |
| 12(← 20) | 그대로 | — |
| 13(← 20-1) | 「"targets"」(두 번) | 「"subjects"」 · 「이번 말이 대상(…)을 말하거나 그 대상에 대해 물으면」 그대로 |
| 14(← 20-2) | 「규칙 11 의 코드」 · 「규칙 11 의 kinds」 · 「규칙 11 의 (나) · (가) · (다)」 | 「규칙 11」 → 「새 10」 |
| 15 · 16(← 20-3 · 20-4) | 그대로 | — |
| 17(← 20-5) | 「부위 필터는 sites 를 그대로 쓴다」 | 「부위 필터는 지금 주제의 site 를 쓴다」 |

`fetch.about` 값 `"targets"` → `"subjects"` 는 `verify.FETCH_ENUMS` · `FETCH_DEFAULT`(`verify.py:25-27`) · `fetch_read.Plan`(`fetch_read.py:43` · `:54`)이 같은 값 이름을 받게 WP-1 에서 함께 바꾼다(값 이름만 · 뜻 같음).

---

## 3. 걷어 낼 것 — 리포트 §2 전 줄(58 행 · 판단 48 + 셈 밖 10)

처분: **지움**(새 흐름에 할 일 없음) · **남김**(데이터 → §4 D 번호) · **1차**(1차 몫 — 주제 목록 출력이 대신).

### 3-1. 판단 48 줄

| # | 리포트 §2 판단(자리) | 근거 | 처분 | 새 흐름 |
|---:|---|---|---|---|
| 4 | talk 잇단 N 번 → new(`verify.py:187-188`) | 뜻 | 지움 | kind 없음 |
| 5 | 목록 밖 · 겹친 코드 버림(`verify.py:196-212`) | 데이터 | 남김 | D2 |
| 6 | 같은 이름 넓은 것 하나(`verify.py:215-230`) | 데이터 | 남김 | D3 |
| 8 | follow + [] → 앱이 대상 고름(`verify.py:235-246` · `turn_kind.py:58-70`) | 뜻 | 1차 | `subjects` |
| 9 | sites → 대상 끝(`verify.py:247-261`) | 데이터 | 지움 | 부위 = 주제 칸 |
| 10 | 거둠은 살아 있는 것만(`verify.py:263-280`) | 데이터 | 지움 | withdraw 칸 없음 |
| 11 | 뺌 표 제한(`verify.py:281-294`) | 데이터 | 남김 | D2(칸 ↔ 표 맞춤) |
| 12 | pairs 검증(`verify.py:295-304`) | 데이터 | 지움 | pairs 칸 없음 |
| 13 | 거둠만 → talk(`verify.py:316-320`) | 뜻 | 지움 | kind 없음 |
| 14 | out 이름 명동점 일치 → out 거둠(`turn.py:625-635`) | 데이터 | 남김 | D5 |
| 15 | HA1 고민 부위 → 이번 턴 부위(`turn.py:774-816`) | 데이터 | 1차 | 부위 칸은 1차가 냄 · 점은 D9 |
| 16 | 케이스 = 같은 말(`turn.py:642-698`) | 뜻 | 1차 | — |
| 17 | 말 속 제품 이름 → 제품(`turn.py:700-772`) | 데이터 | 1차 | D6 이름 줄을 입력으로 줌 |
| 18 | follow 대상 이번 턴 칸에서 뺌(`topics.py:133-135`) | 뜻 | 지움 | 이번 턴 칸 없음 |
| 19 | KOS 이름 일치 → 시술 칸(`topics.py:145-151`) | 데이터 | 남김 | D6(입력 줄로만 · 칸에 안 넣음) |
| 20 | 제품 → 시술 칸 채움(`turn.py:927-943`) | 데이터 | 지움 | 고르기 교체가 없어 필요 없음(리포트 §4 C5 HIFU 남음도 사라짐) |
| 21 | 부위 → 시술 짝 · 찢기(`turn.py:818-925` · `topics.py:583-610`) | 뜻 | 1차 | 부위마다 주제를 1차가 냄 |
| 22 | HS1 하위 고민(`turn.py:863-893`) | 데이터 | 1차 | — |
| 23 | 찢기 적용(`topics.py:613-722`) | 뜻 | 1차 | — |
| 24 | 0 짝 → 주제 안 만듦(HS2) | 데이터 | 남김 | D7 |
| 25 | 부위 잇기 OU7(`site_filter.py:33-42`) | 뜻 | 1차 | — |
| 26 | 같은 이름 부위 = focus 일 때만 거름(`site_filter.py:46-55`) | 뜻 | 지움 | 거르개 부위 = 지금 주제 부위 |
| 27 | 바로잡기 표지 낱말 · `undo`(`topics.py:58-68` · `:309`) | 뜻 | 1차 | — |
| 28 | HU1 새 값 고르기만 → 교체(`topics.py:316-323`) | 뜻 | 1차 | — |
| 29 | 만든 주제 지움 · 사진 복원(`topics.py:324-337`) | 뜻 | 1차 | 1차가 앞 주제 목록을 그대로 다시 냄 · 사진(`last`) 지움 |
| 30 | 복원 뒤 그대로(`topics.py:339-343`) | 뜻 | 1차 | — |
| 31 | 넓히기 표지 낱말 · `widen` · HW1(`topics.py:71-73` · `:345-365`) | 뜻 | 1차 | — |
| 32 | 거둠은 지금 주제만(`topics.py:366-370`) | 뜻 | 1차 | — |
| 33 | HQ2 명동점 0 고르기 버림(`topics.py:379-389`) | 데이터 | 남김 | D7(값 0 표지) |
| 34 | HQ0 「?」 + kinds = 물음(`turn.py:637-640`) | 뜻 | 지움 | 부호 판정 0 |
| 35 | HQ1 물음이면 얼림(`topics.py:391-402`) | 뜻 | 1차 | — |
| 36 | 이번 턴 칸 0 → 그대로(`topics.py:404-406`) | 데이터 | 지움 | 1차가 같은 목록을 냄 |
| 37 | O-15 정보 질문 · 가격 낱말(`topics.py:76-79` · `:407-412`) | 뜻 | 1차 | — |
| 39 | 부딪힘 = 부위 · 고민(`topics.py:209-219`) | 뜻 | 1차 | — |
| 40 | O-14 같은 값 앞 주제로(`topics.py:201-206` · `:424-427`) | 뜻 | 1차 | `current` |
| 41 | 깊게(`topics.py:429-431`) | 뜻 | 1차 | — |
| 42 | 되돌림 · to · 물음 · add_zero(`topics.py:433-459`) | 뜻 | 1차 | `current` · 0 은 D7 |
| 43 | 새 주제 · 0 이면 LS1 · LS3(`topics.py:460-479`) | 데이터 | 남김 | 새 주제는 1차 · 0 은 D7 |
| 44 | 부위 · 고민 빈 칸만 채움(`topics.py:171-173`) | 뜻 | 1차 | — |
| 45 | **고르기 교체**(`topics.py:174-176`) | 뜻 | 1차 | 더함 · 바꿈은 1차가 주제 목록으로 냄 |
| 46 | 효과 교체 · 쉼 풂(`topics.py:177-183`) | 뜻 | 1차 | — |
| 49 | HP1 효과 쉼(`topics.py:499-514`) | 데이터 | 지움 | 효과를 둘지는 1차가 정함 · 0 인 값은 D7 표지로 보임 |
| 50 | 고르기 교체 0 이면 따름(`topics.py:526-529`) | 뜻 | 지움 | D7 하나로(0 이면 앞 목록 + 까닭) |
| 51 | LS2 칸 하나씩 빼 봄(`topics.py:530-549`) | 데이터 | 지움 | D7 |
| 52 | HL1 앞 목록 표지(`topics.py:556-560`) | 데이터 | 남김 | D7 `zero` 표지 |
| 55 | 객체 다시 나옴 → confirmed · 더하기만(`state.py:91-130`) | 뜻 | 지움 | 객체 없음 |
| 56 | 같은 이름 부위 짝 고민(`state.py:161-167`) | 데이터 | 지움 | 객체 없음 |
| 58 | 앞 물음에 답했나(`state.py:188-205`) | 데이터 | 남김 | D10 |

센 수(48): 뜻 27 = 지움 7(#4 · 13 · 18 · 26 · 34 · 50 · 55) + 1차 20 · 데이터 21 = 남김 10(#5 · 6 · 11 · 14 · 19 · 24 · 33 · 43 · 52 · 58) + 지움 8(#9 · 10 · 12 · 20 · 36 · 49 · 51 · 56) + 1차 3(#15 · 17 · 22). **합계 지움 15 · 남김 10 · 1차 23.**

### 3-2. 셈 밖 10 줄

| # | 판단 | 처분 |
|---:|---|---|
| 1 | JSON 둘이면 끝 객체(`verify.py:103-117`) | 남김 D1 |
| 2 | JSON 깨짐 한 번 더 부름(`turn.py:453-470`) | 남김 D1 |
| 3 | 첫 턴 follow → new | 지움 |
| 7 | talk 면 대상 버림 | 지움 |
| 38 | 첫 주제 | 1차 |
| 47 | 국가 교체 | 1차 |
| 48 | 뺌 더함 · 다시 말한 값 지움 | 1차 |
| 53 | 첫 주제 막혀 칸 0 → 주제 안 만듦 | 남김 D7 |
| 54 | sure → said/guess · how | 지움 |
| 57 | focus = 끝 said 고민 | 1차(`current` 주제의 고민 칸) |

### 3-3. 상담 객체(`state.py`)를 읽고 쓰던 곳 — 전수(0.1.1 넓힌 grep)

grep(앱 레포 `a21c888` · 0.1.0 grep 에 `st.` 별칭 · `obj` 인자를 더함):

```bash
grep -rnE '\bst\.|\bcst\.|\bobj\b|self\.obj|conv\.consult\b' clinic_chat/consult/*.py | grep -v '^clinic_chat/consult/state.py'
```

**결과 142 줄 · 14 파일**: `turn.py` 38 · `blanks.py` 31 · `plan.py` 24 · `listing.py` 11 · `synergy.py` 7 · `material.py` 6 · `sites.py` 5 · `verify.py` 5 · `turn_kind.py` 4 · `understand.py` 4 · `carry.py` 2 · `close.py` 2 · `site_filter.py` 2 · `e8.py` 1. 0.1.0 grep(63 줄) 밖에서 더 잡힌 것은 `st.` 별칭 31 줄(blanks 15 · plan 11 · synergy 2 · turn_kind 3)과 `obj` 인자 · 함수 머리 줄이다.

**바꾸는 길**: 객체(저장 · 급 · 갱신)를 두지 않는다. 객체를 인자로 받던 함수(`blanks` · `plan` · `listing` · `synergy` · `sites` · `close`)는 **「주제 보기」** 를 받는다. 주제 보기는 매 턴 주제 목록에서 짓는 읽기 전용 dict 이고 저장하지 않는다(장부에도 안 씀). 칸은 아래와 같다:

| 주제 보기 칸 | 짓는 법(데이터만) | 대신하는 객체 칸 |
|---|---|---|
| `concerns` | 지금 주제 `concern` 값 | `obj["concerns"]`(급 없음 — 모두 「축」) |
| `sites` | 지금 주제 `site` 값 | `obj["sites"]` |
| `subjects` | 지금 주제 `procedure` + `product` 값 | `obj["subjects"]` |
| `focus` | 지금 주제 `concern` 첫 값(1차가 낸 차례) · 없으면 None | `obj["focus"]` |
| `procedures` · `concern_sites` | 그 턴 `plan.derive`(`plan.py:246-283`)가 지금처럼 허브 읽기로 짓되 **주제 보기에 붙임**(턴 지역 · 저장 안 함). `concern_sites` 는 모든 주제의 `concern` 으로 지음(점은 지금도 대화 누적 — D9) | `obj["procedures"]` · `obj["concern_sites"]` |

`st.axis_items(obj, 칸)` · `st.focus_item` · `st.node` · `st.SLOT_OF` · `st.TERMINAL` 은 주제 보기 위 같은 이름의 작은 함수(~30 줄 · `topics.py`)로 옮긴다. 급(`said` · `guess` · `confirmed`)은 없다 — `axis_items` 는 칸 값 전부다.

`asked` · `shown` 은 상태가 아니라 **대화 기록**(되묻기 횟수 · 되풀이 막기)이다. 장부 턴 줄에서 되읽는 대화 값(`conv`)으로 옮긴다. `asked` 는 장부 턴 줄 `consult.ask` 로 되읽는다. `shown` 가운데 읽는 곳이 있는 것은 `shown.synergy`(`synergy.py:115` · `:153` · diff 줄 `:132`)뿐이라 이것만 대화 기록으로 옮긴다. `shown.lists`(`turn.py:1403-1406`) · `shown.info`(`:1427`)는 읽는 곳이 0 이라 지운다. 판단 재료가 아니므로 새 상태 칸이 아니다.

| 파일(줄 수) | 자리 | 바꿈 |
|---|---|---|
| `turn.py`(38) | `:364-365` 객체 만들기 · focus0 | 주제 보기 짓기 · `focus0` = 앞 턴 주제 보기 `focus` |
| | `:447` 1차 「# 지금 객체」 | 지움(§1-1) |
| | `:476` `verify(…, obj)` · `:507` `sf_mod.decide` | 지움(#10 · 25 · 26) |
| | `:497` `obj["asked"][-1]` → `prev_ask` | 앞 턴 장부 `consult.ask`(대화 기록) |
| | `:499-503` `observe_accepted` · `update` · `mark_answered` | 지움 · 답했나는 D10 |
| | `:506` `self.changed`(diff 에 add · state · withdraw · focus 가 있었나) → `:514` talk 턴 `_after(terminal=not self.changed …)` | `changed` = `understand.changed[]`(§6-1 · 주제마다 앞 → 뒤 칸 차이)가 비어 있지 않음. D11 말만 턴이면 주제 목록이 같아 늘 거짓 → 지금 talk 턴 `terminal` 과 같다 |
| | `:1211-1213` `new_nodes` · `new_guess`(diff 에서) → `blanks._rank` · `pick`(`blanks.py:80-83` · `:93` · `:110-111`) | `new_nodes` = `understand.changed[]` 에서 이번 턴 지금 주제에 새로 든 값(`table:code`) · `new_guess` 는 지움(급 없음 · 순위 칸에서 그 항을 뺌) |
| | `:1248` `_viewing` W-2(같은 턴 새 고민이 이김 · diff 를 봄) | `_viewing` 과 같이 지움(누른 것은 「# 누른 것」 입력 줄 · 1차 몫) |
| | `:1194-1206` `plan_mod.derive` · `list_calls` · `run` · `syn_mod.run` · `state_list` · `marks` | 인자 = 주제 보기 |
| | `:1200` `cnames` | 주제 보기 `concerns` |
| | `:1215` · `:1224` · `:1460` `blanks_mod.count` · `pick` · `record` | 인자 = 주제 보기 · `record` 는 대화 기록 `asked` 에 |
| | `:1220-1222` `qy7_new`(`kind` · `sure` · focus) | §3-4 |
| | `:1241-1264` `_viewing`(객체에 고민 더함 · focus 바꿈) | 지움 → 「# 누른 것」 입력 줄(1차 몫) |
| | `:1288` `close_mod.synergy_empty(self.obj, …)` · `:1291` `close_mod.alt(…, focus)` | 주제 보기 |
| | `:1349` `cst.find` 이름 | 주제 보기 칸 이름 |
| | `:1374` `mat.consult_view` | 지움(3차 블록) |
| | `:1400-1408` `shown.lists` · `site_pairs` · focus | `shown.lists` 지움(읽는 곳 0) · 주제 보기 |
| | `:1424-1427` `cst.SLOT_OF` · `shown.info` | `detect.SLOT_OF_TABLE` · `shown.info` 지움(읽는 곳 0) |
| | `:1465` 장부 `after: self.obj` | 지움 → `consult.topics` · `active_topic` · `zero` |
| `blanks.py`(31) | `st.*` 15 · `_asked_n` · `record`(`asked`) · `count` · `_rank` · `pick` | 주제 보기 · 대화 기록 `asked`. **BK5 `confirm`(`:63-71` · 급 `guess`)은 지움** — 급이 없다. 애매한 것을 주제에 넣을지는 1차 몫이고, 확인이 필요하면 3차가 답 안에서 묻는다(3차 규칙 그대로) |
| `plan.py`(24) | `qy1_calls` · `list_calls` · `run` · `derive` · `st.*` 11 | 주제 보기 · `derive` 가 쓰던 `obj["procedures"]` · `obj["concern_sites"]` 는 주제 보기에 붙임 |
| `listing.py`(11) | `state_list` · `view_codes` · `view_list` · `obj["procedures"]` | 주제 보기 |
| `synergy.py`(7) | `run` · `marks` · `shown.synergy` · `st.*` 2 | 주제 보기 · 대화 기록 `shown` |
| `material.py`(6) | `consult_view`(`:393-400`) | 지움 |
| `sites.py`(5) | `site_pairs` · `viewable_subs`(`concern_sites` · `concerns`) | 주제 보기 |
| `verify.py`(5) | `cst` import · `_live` · `verify(obj)` | 지움 |
| `turn_kind.py`(4) | `st.SLOT_OF`(OBJ_TABLES) · `follow_target`(`st.axis_items` · `focus_item`) | 지움(follow 없음) · `prev_block` 남김 |
| `understand.py`(4) | `turn_message(obj)` 「# 지금 객체」(`:174-201`) | 지움 |
| `close.py`(2) | `synergy_empty(obj)` · subjects | 주제 보기 |
| `site_filter.py`(2) | 파일 | 지움 |
| `carry.py`(2) | 꺼진 가지(`consult_state=off` · `turn.py:181-183`) | 손대지 않음(밖) |
| `e8.py`(1) | `turn_message([], cst.empty(), …)` | 실측 도구 · 인자만 맞춤 |

합 38 + 31 + 24 + 11 + 7 + 6 + 5 + 5 + 4 + 4 + 2 + 2 + 2 + 1 = **142**(파일 단위 셈 · 줄 묶음은 파일 안 처분으로 · P2-8).

### 3-4. 없어지는 1차 칸(`targets` · `kind` · `sites` · `withdraw` · `pairs` · `topic` · `sure`)을 읽던 곳 — 전수

grep: `grep -rnE '\bacc\.(kind|targets|sites|withdraw|pairs|topic|follow_target)\b|\.sure\b|turn_kind' clinic_chat/consult/*.py prompts/consult.json`(state · site_filter · verify 는 파일째 처분 · §3-3)

| 칸 | 읽는 곳 | 하던 일 | 새로 |
|---|---|---|---|
| `kind == "talk"` | `turn.py:480-485` | 2차(허브)를 안 부름 | **D11 말만 턴**(§4) — 같음 |
| `kind` | `turn.py:1353-1366` · `prompts/consult.json:150` · `jev_state.turn_kind`(`prompt.py:34` · `:191` · `consult.json:246`) | 3차 메시지 talk 꼴(앞 턴 블록 · 새 재료 0) · 「앱 판정 turn_kind」 | D11 이면 talk 꼴(지금 그대로) · 아니면 `"new"` · `jev_state.turn_kind.follow` 문장 지움 |
| `kind` · `targets` | `turn.py:1033` `cond["unmatched"]` → 3차 R22 끝 구절 | 이번 말에서 목록 대상을 못 찾음 | `unmatched` = `subjects` 가 빔 · 주제 목록이 앞과 같음 · (`out` 이거나 `kinds` 있음) · `fetch.about` ≠ `"topic"`(지금 주제를 대상으로 한 물음은 뺌 · 예 S07 T3) — 물었는데 대상이 없음(1차 출력 칸 · 데이터) |
| `kind` · `sure` | `turn.py:1219-1221` `qy7_new` → `blanks.pick` | 부위만 새로 든 턴 → 그 부위 고민 선택지 | `qy7_new` = 이번 턴 지금 주제에서 바뀐 칸이 `site` 뿐 · `concern` 칸이 빔(앞 → 뒤 칸 비교 · 데이터) |
| `targets` · `follow_target` | `turn.py:1107-1114` → `fetch_read.Ctx(targets=…)`(`fetch_read.py:165`) | 2차 자료 대상 | `subjects` 코드 |
| `targets` | `material_read.py:50` `entries_of` | 2차 입구 | `subjects` |
| `targets` · `sure` · `how` | `turn.py:1447-1451` 장부 턴 줄 `targets[]` → `turn_kind.prev_state` · 1차 대화 블록 「→ 고른 대상」 | 앞 턴 대상 이름 | 장부 턴 줄 `subjects[]`(`{table, code, name}` · sure · how 없음) |
| `sites` | `turn.py:507` 거르개 · `:488` `build_walk(…, self.sf["sites"], …)` | 2차 부위 거르개 | 지금 주제 `site` 코드 |
| `withdraw` | `turn.py:502` · `:588` | 객체 · 주제에서 지움 | 없음(1차가 주제에서 뺌) |
| `pairs` · `topic` | `turn.py:581-592` | 찢기 · 주제 판단 | 없음(1차가 주제 목록) |
| `follow_target` · `turn_kind` 장부 | `turn.py:482` · `:574` · `:1469` · `e6.py:40-52` · `:84-89` | 장부 · 옛 실측 스크립트 | 장부에서 지움 · `e6.py` 는 옛 도구라 손대지 않음(밖) |

**`talk` 대신 D11 을 고른 까닭**: 「늘 2차를 부름」 은 인사 · 맞장구 턴마다 허브 · 재료 비용이 늘고 3차 talk 꼴 갈래가 바뀐다. D11 은 1차 출력 칸만 보는 같음 비교라 새 칸 · 뜻 판단이 없고, 지금 talk 갈래 코드를 그대로 쓴다.

### 3-5. 3차 프롬프트 — 옛 표지 · 「상담 상태」 를 읽는 줄

grep: `grep -noE 'pick_zero|list_held|out_pick|asked_pick|suspended|blocked|unmatched|undo|widen|turn_kind|topic_move|ask_topic|상담 상태' prompts/consult.json`(pick 줄 333 = §2 처분 · 그 밖 14 줄 = 검수 grep 13 + `topic_move` · `ask_topic` 1)

| 줄 | 지금 | 처분 |
|---|---|---|
| 75 · 76 · 158 · 159 | 「## 상담 상태」 블록 머리 · 설명(두 판) | 지움(블록 지움) |
| 257 | `turn_headers.consult` 「## 상담 상태」 | 지움 |
| 87 | 「`ask` 가 없으면 상담 상태에 대해 묻지 않는다」 | 「상담 상태」 → 「주제」(낱말만) |
| 150 | 「`turn_kind` 가 `talk` 면 새 자료가 없다」 | 그대로(D11 이 talk 를 냄) |
| 246 | `jev_state.turn_kind`(new · talk · follow) | `follow` 문장 지움 · new · talk 그대로 |
| 388 R8 | `blocked`(명동점 0) | R13 새 문장에 합침 · 지움 |
| 392 R12 | `topic_move` return · `ask_topic` · 끝 문장 「excluded 가 있으면 뺀 시술 · 제품을 빼고 말한다」 | **고침**: `topic_move` · `ask_topic` 두 구절만 지우고 `excluded` 문장은 남긴다(`excluded` 는 주제 `exclude` 칸 · `kos_block.py:272-273` 로 남는 표지 · 3차가 읽는 줄은 이 하나 — `grep -no excluded prompts/consult.json` → 392). 주제가 바뀐 사실은 R11 `topic_change`(= `current` 가 앞 턴 `current` 와 다름 · 데이터) |
| 393 R13 | `pick_zero` 「앞 목록으로 대신하지 않는다」 · `undo` · `widen` | **새 문장**: 「R13. 조건 줄의 zero 는 명동점 진료항목이 0 인 값(values)과, 주제 셈이 0 이라 앞 목록을 그대로 보이는 중인지(held)다. 그 값으로는 명동점 진료항목이 없다고 병원 사실로 말하고, 화면 목록(held 면 앞 목록)과 어긋나는 말을 하지 않는다.」 — 결정 3(0 이면 앞 목록 + 까닭)과 맞음 · undo · widen 구절 지움 |
| 398 R18 | `list_held` | 지움(R13 에 합침) |
| 399 R19 | `out_pick` · `asked_pick` · `suspended` | 지움(R13 · D7 에 합침 · 나머지 표지 없어짐) |
| 402 R22 | absent 줄 · 끝 구절 `unmatched` | 그대로(`unmatched` 는 §3-4 데이터로 지음) |

`kos_block.py:259-268`(`topic_move` · `undo` · `widen` · `pick_zero` · `list_held` · `out_pick` · `asked_pick` · `suspended` · `ask_topic`) · `:273-274`(`blocked`) → `zero` 한 칸 · `topic_change` · `excluded` 만 남긴다. `:253-255` `changed`(이번 턴 칸 `turn_conditions` 에서 지음 · 3차 프롬프트가 읽는 곳 0 · grep 0)는 지운다. 3차 프롬프트 줄 수: R 줄 3 개 지움(R8 · R18 · R19) · 2 개 고침(R12 · R13) · 블록 줄 5 지움 · 2 고침(낱말) · 그대로 2(150 · 402) = 14. 192 턴 판에서 3차 문장도 바뀐다는 것은 §6-1 에 기록한다.

---

## 4. 앱에 남는 데이터 규칙

| D | 규칙 | 들어온 자리(지금) | 표지 칸 |
|---:|---|---|---|
| D1 | 1차 JSON 받기: 끝 완결 객체 · 깨지면 한 번 더 부름 · 또 깨지면 앞 주제 목록 그대로(첫 턴이면 「입구 없음」) | `verify.py:103-117` · `turn.py:453-470` · `:552-561` | `understand.retry` · `understand_error` |
| D2 | 코드 확인: gold 목록에 있는 `table:code` 만 · 칸 ↔ 표 맞음(`site` 칸 = site 표 …) · 같은 값 한 번 | `verify.py:196-212` · `:281-294` | `understand.dropped[]` |
| D3 | 같은 이름의 계열 · 시술 · 제품은 넓은 것 하나 | `verify.py:215-230` | `understand.merged[]` |
| D4 | 주제 id · 갱신 대상: ① 갱신 대상 = 1차 입력 # 주제 에 **보인** 주제(지금 + `chat_topic_max` 안 앞 주제 · `topics.visible_prev` `topics.py:567-570`). ② 보인 주제를 1차가 안 내면 그 주제를 지운다(출력 = 보인 주제의 전체). ③ 한도 밖(안 보인) 주제는 그대로 둔다. ④ 있던 id 는 그대로 · `n1` … · 모르는 id 는 새 id 를 매기고 `current:"n1"` 도 그 새 id 로 바꾼다. ⑤ 1차가 한도를 넘게 내도 그대로 받는다(한도는 보이는 수). ⑥ `current` 가 없거나 모르는 id 면 앞 `current`(지워졌으면 목록 마지막) | 새(id 검사 · 칸 아님) | `understand.ids_fixed[]` · `understand.dropped_topics[]` |
| D5 | `out_names` 가 모두 명동점 이름과 같으면 `out` 거둠 | `turn.py:625-635` | `accepted.out_cleared` |
| D6 | 이번 말 안 명동점 이름 일치(NM 길)를 1차 **입력 줄로** 줌(칸에 넣지 않음) | `detect.name_hits` · `topics.py:145-151` | `items.name_hits` |
| D7 | 셈 · 0(주제마다): ① `c` = `detect.items(주제 칸)`. ② **`zero.values`** = 고르기(`procedure` ∪ `product`) 값이 둘 이상이거나 `c` = 0 일 때만, 값 v 마다 `detect.items(주제 칸 · 고르기 = {v})` 가 0 인 v(고르기 값이 없으면 `[]`). ③ `c` > 0 → `items` = `c`(셈 결과) · `held` = false. ④ `c` = 0 → `held` = true · 칸은 1차 값 그대로 · `items` = 그 주제의 앞 턴 `items`(새 주제면 `[]`) · 장부 `topics[].items` = 보인 목록(화면과 같음) · 다음 턴 1차 입력 `(n)` 자리 = `(0 · 앞 목록 k 보임)`(§1-1). ⑤ `values` 가 비고 `held` 가 false 면 `zero` 칸을 쓰지 않는다 | `topics.py:379-389` · `:460-479` · `:526-564` · `:646-665` | `consult.zero{topic, values, held}`(`pick_zero` · `out_pick` · `list_held` · `split_blocked` · `suspended` · `blocked` · `ls` 7 표지를 대체 — 까닭: 0 처리를 한 꼴로 · 줄어듦) |
| D8 | 허브 오류면 이 턴은 주제 목록 · 목록을 바꾸지 않음 | `turn.py:595-604` | `hub_error` |
| D9 | 얼굴 점 = 주제 `site` + 주제 `concern` 의 허브 부위(「직접」) · 쌓임 | `turn.py:944-960` | `topics[].sites` |
| D10 | 앞 물음에 답했나 = 물은 선택지 값이 이번 주제 목록에 들어옴(BK5 는 지움 · §3-3) | `state.py:188-205` | `consult.ask.answered` |
| D11 | 말만 턴 = `subjects` 빔 · `kinds` 빔 · `out` false · 주제 목록(D2 ~ D4 뒤)이 앞 턴과 같음 → 2차 안 부름 · 3차 talk 꼴(§3-4) | `verify.py:232-234` · `turn.py:480-485` · `:1353-1366`(지금 `kind == "talk"`) | 장부 `consult.turn_kind` = `talk` · `new`(이름 그대로 · 값은 D11 결과) |

- 줄 수(예상 · 남는 몸):

  | 파일 | 지금 | 예상 | 남는 것 |
  |---|---:|---:|---|
  | `topics.py` | 726 | ~150 | D4 · D7 · 주제 보기 · 보기 함수(`axis_items` 꼴 ~30) |
  | `state.py` | 209 | 0 | — |
  | `verify.py` | 321 | ~150 | D1 ~ D3 · D11 · fetch · kinds |
  | `site_filter.py` | 56 | 0 | — |
  | `turn_kind.py` | 70 | ~20 | `prev_block`(D11 talk 꼴) |
  | `turn.py` 상태 쪽(`:492-508` · `:549-961` · `:1233-1269`) | ~467 | ~150 | D5 · D6 · D8 · D9 · 셈 부름 |
  | **합** | **~1,850** | **~470** | 시험(`tests/test_v05_topic_tuple.py` · `test_v05_fix_e.py` 등)은 같이 줄인다 · 수는 WP-2 리포트 |

- `detect.py`(셈)는 그대로다. `kos_block.py` 는 표지 칸만 `zero` · `topic_change` 로 줄인다(§3-5). 객체를 받던 2차 · 3차 쪽 함수는 인자만 주제 보기로 바꾼다(§3-3). 3차 프롬프트는 §3-5 처분.

---

## 5. 대체되는 앞 계약

| 앞 계약 | 이 SPEC 의 대체 자리 |
|---|---|
| SPEC-010 D-22 주제 자동 넘김 · 되돌림 | §1-2 `topics[]` · `current`(1차) · D4 |
| SPEC-010 D-23 주제 = 칸 묶음 · 판단 1 ~ 5 · 「이해 호출은 참고 · 규칙이 정본」 | §0 결정 1 · 2(1차가 정본) · §1-2 칸 묶음은 같은 칸 |
| SPEC-010 §5-0b TT1 ~ TT16 · CD2 누적 | §3-1 #39 ~ 46 → 1차 |
| SPEC-010 §5-3 TS · RL1 ~ RL10 | §3-1 #21 · 23 · 42 → 1차 · 0 은 D7 |
| SPEC-012 HQ0 · HQ1 · HQ2 | #34 지움 · #35 1차 · #33 → D7 |
| SPEC-012 HU1 | #28 ~ 30 → 1차(사진 `last` 지움) |
| SPEC-012 HP1 · HW1 | #49 지움 · #31 → 1차 · 0 인 값은 D7 |
| SPEC-012 HA1 · HS1 · HS2 | #15 · 22 → 1차 · #24 → D7 · 점은 D9 |
| SPEC-012 HL1 | #52 → D7 `zero.held` |
| SPEC-012 §3-E HC1 · HN2 · HO1 · FL3 | #16 · 17 → 1차(HN2 는 D6 입력 줄) · HO1 → D5 · FL3 → D1 |
| SPEC-012 부록 C 표지 낱말 · 가격 낱말 · 「남는 꼴」 | 전부 지움(#27 · 31 · 37 · 34) — 낱말 · 부호 판정 0 |
| 11-23 사용자 규칙(표지 낱말 · 교체 0 이면 따름 · 시술 부딪힘 뺌 · 제품 = 시술 고르기) | #27 · 31 → 1차 · #50 → D7 · #39 → 1차 · #20 지움 |
| SPEC-012 §3-D 결정 칸 연속 재생(머리 따라감) | §6 측정 그대로(정답표 같음) |

---

## 6. 측정

### 6-1. 판

| 무엇 | 값 |
|---|---|
| 기존 | 13 시나리오 × 3 = **192 턴 전부**(1차 프롬프트가 모든 턴에 실려 부분 실측 금지) · `quality/run.py` · `score.py` 채점 0.6 · `answers.json`(gold `8f65957f`) · 기준선 after6 99.3% |
| 새 | 아래 7 시나리오 × 3 = 63 턴 · 정답은 `build_answers.py` `SPEC` 에 더함(허브 · 매핑으로 풂 · R2 묶음은 기존처럼 ⚑ 사람 확인) · 「기록」 칸은 채점 밖(값만 남김) |
| 장부 꼴(채점이 읽는 칸) | `consult.topics[]` = `{id, conditions{site · concern · effect · procedure · product: [{table, code, name}], country, exclude: [{table, code, name}]}, items, sites, created_turn}` · `consult.active_topic` 꼴을 **지킨다**(앱이 1차의 `"table:code"` 를 gold 이름으로 풀어 옮김 · `last` 사진만 지움). `score.py` 가 읽는 칸(`:217` · `:232` · `:265` · `:389` · `:600-609` · `:653-655`)이 같으므로 **`score.py` 0 줄 변경**. `run.py` `KEEP_CONSULT`(`:194-195`)에 `"zero"` 한 낱말을 더한다(기록). 없어지는 `items.turn_conditions` · `blocked` · `pick_zero` · `consult.after` · `follow_target` 은 빈 값(None)으로 남아도 된다 — `score.py` 는 이 칸을 읽지 않는다(grep 0). `turn_kind` 는 D11 값 |
| 바뀐 판 | 192 턴 판에서 바뀌는 것 = 1차 프롬프트 · 1차 입력 · **3차 프롬프트 §3-5 줄** · 앱 상태 코드. 실측 리포트 머리에 함께 적는다 |
| 기록(P2 넘김) | S16 이 기준선(지금 코드 63 턴)에서 통과로 나오면 「새 꼴 아님」 이라고 적는다(0 꼴은 S15 기록이 봄 · 재검수 P2-2) · 기준 18 이 「처음 떨어짐 = 코드 탓」 이면 `mix_check`(`score.py:621-624` · 한 주제 얼굴 부위 둘 이상 = 섞임) 채점 꼴 때문인지 실측 리포트에 적는다(채점 고침 아님 · 재검수 P2-6) |
| 기록 | 기준별 전 → 후 · 1차 토큰(입력 · 캐시 쓰기 · 출력) 턴당 전 → 후 · 턴당 비용 전($0.087) → 후 · 1차 ms · 턴당 허브 호출 수 전 → 후(D7 값별 셈 · P2-7) · 주제마다 앞 → 뒤 칸 차이(장부 `understand.changed[]` 기록 칸 · 규칙 아님 · 안 바뀐 주제 흔들림을 보려고 · P2-4) |

### 6-2. 새 시나리오(리포트 §4 ✗ · △ 칸)

정답은 **`build_answers.py` `SPEC` 의 기존 키로만** 쓴다: `must`(R1 `named` · R2 `concern`) · `only` · `not_named` · `nots` · `same_as` · `topic{same_as, new, remember}` · `ask` · `crit` · `check`(⚑). 그래서 `score.py` 를 고치지 않는다. 주제 칸 값(`procedure ∋` · `product ∌` · `zero.values`)은 「기록」 열로 둔다(채점 밖 · 장부에서 값만 셈). 묶음 이름은 매핑 `groups[].kos_procedure` 다. 「사각턱」 은 `build_answers.py` `S` 부위표(`:181-182`)에 한 줄 더한다(데이터).

| S | 리포트 §4 칸 | 말(차례) | 마지막 말 정답(기존 키) | 기록(채점 밖) |
|---|---|---|---|---|
| S14 | 추가 × 시술만 | ① 보톡스 맞고 싶어 ② 필러도 같이 받고 싶어 | ② `must=[named 보톡스, named 필러]` · `crit=[1, 5]` | 주제 `procedure` 값 |
| S15 | 동의 + 추가 × 시술 + 조건 | 장부 conv 376daf L311 ~ L329 의 8 말 그대로(T3 = L315 「시술 원리를 알려줘」) | T8 `must=[named 울쎄라 @볼]` · `crit=[1]` | 주제 수 · `procedure` · `product` 값 · `zero.values` · 이마주름보톡스 · 스킨보톡스 · 얼굴보톡스 묶음이 G 에 있나 · 답에 「짚지 못했어요」 꼴(기준 10 — FT5 에 달려 §8 밖 · P2-2) |
| S16 | 추가 × 고민 | ① 볼이 처져서 고민이야 ② 울쎄라도 같이 받고 싶어 | ② `must=[named 울쎄라 @볼]` · `crit=[1, 5]`(울쎄라 × 볼처짐 = 울쎄라피 프라임 · 리포트 §1-1 T7 목록 5) | 주제 칸 · G 묶음 |
| S17 | 「?」 없는 정보 질문 × 시술 + 조건 | ① 볼처짐에 울쎄라 받고 싶어 ② 보톡스 부작용 알려줘 | ② `same_as=1`(R8) · `ask="adverse"` · `crit=[1, 8, 12]` | 주제 `product` 값 |
| S18 | 추가 + 물음 × 시술만 | ① 보톡스 맞고 싶어 ② 필러도 같이 받으면 효과는 어때? | ② `must=[named 보톡스]` · `crit=[1, 5]` | 주제 `procedure`(필러가 들었나) · 답 효과 말 |
| S19 | 다른 주제와 같이 × 주제 둘 이상 | ① 사각턱에 보톡스 맞고 싶어 ② 볼처짐도 고민이야 ③ 아까 사각턱 보톡스도 같이 받을래 | ③ `topic={remember: {사각턱: 보톡스}}` · `crit=[18, 20]` | `current` · 두 주제 칸 |
| S20 | 제품 거둠 × 시술 + 조건 | ① 볼처짐에 울쎄라 받고 싶어 ② 울쎄라는 빼줘 | ② `not_named=[울쎄라]` · `nots=[outside]` · `crit=[1, 2]` | 주제 `product` 값 |

- S16 은 0.1.0 의 순환 정답(「G = 그 주제 칸 셈 결과」)을 버리고, 0 이 아닌 데이터 짝(울쎄라 × 볼처짐)으로 바꿨다. 보톡스 × 볼처짐 = 0 꼴은 S15 기록 칸이 본다.
- `ask="adverse"` · `not_named` · `remember` 는 기존 키다(`build_answers.py` S05 T3 · S07 · S03 T3 꼴). 판정 자리가 실제로 서는지는 WP-3 이 `score.py` 를 돌려 확인한다(코드 고침 0).

### 6-3. 멈춤 기준

- **마감 조건**: 192 턴 기준별 after6 대비 **코드 탓 하락 0** + 새 63 턴 통과율 **기록**(문턱 없음) + 비용 · 1차 토큰 · 허브 호출 전 → 후 기록.
- **흔들림 가름**(after6 §4 표의 답 글 쪽 방식 · 1차 출력 꼴이 바뀌어 1차 출력 대조는 쓰지 않음): 떨어진 칸(시나리오 · 턴 · 실행 · 기준)이 base2 · after3 · after5f · after6 가운데 한 판에서 **같은 기준으로** 떨어진 적이 있으면 흔들림, 처음 떨어졌으면 코드 탓.
- **끝나는 꼴**: 같은 코드 탓 줄(시나리오 · 턴 · 기준)이 **두 회차 이어** 남으면 회차를 멈추고, 그 줄 목록을 사용자에게 올린다. 실측은 기준선 1 회 + 고친 뒤 1 회가 기본이다.
- P2 · 새 시나리오 fail 은 다음 작업으로 넘긴다.

---

## 7. WP

| WP | 범위 | 끝 조건 |
|---|---|---|
| WP-1 1차 판 | `pick.rules` 새 판(§2 · §2-3 치환) · `fetch.about` 값 이름 · `understand.turn_message` 새 입력(§1-1) · 출력 받기 · D1 ~ D5 · D11(`verify.py`) | 시험: 출력 꼴 받기 · 코드 버림 · id 매김 · D11. 기록: gold 코드가 없는 명동점 이름(지금 `name` 값)이 주제에 못 드는 것 · 실59 · 192 턴 장부 `name_hits` 턴 수(P2-3) |
| WP-2 앱 걷어 내기 · 상태 한 벌 | §3 지움 · 1차 몫 줄 걷기 · `state.py` · `site_filter.py` 지움 · 객체 읽던 142 줄(§3-3) · 없어지는 칸 소비처(§3-4) 전환 · 3차 프롬프트 · `kos_block` 표지(§3-5) · D6 ~ D10 · 장부 꼴(§6-1) · `consult.zero` · `understand.changed[]` | 줄 수 전 → 후 리포트 · 지운 시험 목록 · **새 코드로 기존 시나리오 S03(찢기 · `remember` · 기준 18 · 20) 1 회를 돌려 `score.py` 가 그 시나리오의 기준 칸을 모두 판정함(판정 못 함 na 0 · 오류 0 · 장부 꼴 확인)** — after6 원본 장부는 로컬에 없고 있어도 옛 꼴이라 쓰지 않음 · 재현 conv 376daf T8 재생 1 회(실물) — 통과 꼴 = S15 T8 정답(G ⊇ 울쎄라피 프라임)과 같음 · 기록 칸 값 적기(P2-6) |
| WP-3 새 시나리오 정답 | `scenarios.json` S14 ~ S20 · `build_answers.py` `SPEC` · ⚑ 칸 분리 | 정답표 · ⚑ 목록 → 사용자 |
| WP-4 측정 | 기준선(지금 코드 · 새 시나리오만 63 턴) + 고친 뒤 255 턴 × 채점 0.6 | §6-3 마감 조건 · 비용 · 토큰 표 |

---

## 8. 밖

| 무엇 | 까닭 |
|---|---|
| 재료 초과 FT5(리포트 §6 끝 · 실59 3 턴) | 2 · 3차 자료 크기 문제 · 상태와 별개 |
| 넘긴 목록 6 중 다른 원인 5(같은 날 줄 · 안 물은 안전 · 텍스트 값 충돌 · S03 T3 표 틀림 · S07 T2 이름 빠짐) | 답 재료 · 데이터 · 3차 몫(리포트 §6 표) |
| 최저가 · 장바구니 계산 | 다음 단계(SPEC-010 O-13 · D-23 끝) |
| 비용 줄이기 | 이번엔 기록만(결정 5) |
| `fetch` 규칙 문구(pick 20 ~ 20-5) | SPEC-011 계약 · 칸 이름 치환만(§2-3) |
| S15 기준 10(「짚지 못했어요」 꼴 · FT5 에 달림) · 원래 불만 T9 · T10 을 새 시나리오에 넣을지 | 기록 열로만 둠 · T9 · T10 을 넣을지는 §9-2 시나리오 문장 확인에서 함께 본다(P2-2) |

---

## 9. 사용자 결정 필요(데이터 · 사람 확인만)

| # | 무엇 | 자리 |
|---:|---|---|
| 1 | 새 시나리오 정답표의 ⚑ 칸 — `build_answers.py` 가 허브 · 매핑으로 푼 R1(명시) · R2(고민) 묶음 목록을 사람이 확인(지금 `QUALITY.md` ⚑ 와 같은 방식) | §6-2 · WP-3 |
| 2 | 새 시나리오 말 7 개(S14 ~ S20)를 이 문장으로 쓸지 — S15 는 실물 conv 376daf 8 말 그대로 · T9 · T10 2 말을 더할지(P2-2) | §6-2 |

뜻 갈래 결정 항목은 0 이다.

---

## 부록 A. 검수 지적 → 고친 곳(`review-spec-013.md` · 0.1.0 → 0.1.1)

| 지적 | 고친 곳 | 고친 것 |
|---|---|---|
| P1-1 셈 문장 틀림 | §2-2 새 4 · §1 ④ · §1-2 | 시술 · 제품 = 한 고르기(또는) · 품으면 좁은 쪽 · 뺌(`detect.py:326` · `:353-373`) |
| P1-2 옮긴 문장 속 지운 칸 · `about` 이름 겹침 | §2-3 치환 표 · §1-2 · 새 2 · 10 | 맨 위 칸 `about` → `subjects` · `fetch.about` 값 `"targets"` → `"subjects"` · `kind = new` · `sites` · 「규칙 11」 번호 치환 |
| P1-3 없어지는 1차 칸 소비처 · `talk` | §3-4 · D11 · §1 ③ ⑥ | 소비처 표(11 자리) · D11 말만 턴(데이터 · 까닭 한 줄) · `unmatched` · `qy7_new` 를 데이터로 지음 |
| P1-4 grep 범위 · 파생 칸 · BK5 · 표 밖 줄 | §3-3 | grep 넓힘(142 줄 · 14 파일) · 주제 보기(저장 · 급 없음) · `procedures` · `concern_sites` 는 주제 보기에 턴 지역으로 · BK5 지움 · `turn.py:497` · `:1288` · `:1424` 처분 |
| P1-5 3차 프롬프트 옛 표지 | §3-5 · §4 끝 | 14 줄 처분 · R13 새 문장(앞 목록 + 까닭) · `kos_block.py:259-274` 표지 → `zero` · `topic_change` |
| P1-6 D4 · D7 미정 | §4 D4 · D7 · §1-1 | 보인 주제만 갱신 · 안 내면 지움 · 한도 밖 그대로 · 값별 셈법 · held 때 `items` · `(n)` |
| P1-7 장부 꼴 · 채점 | §6-1 장부 꼴 · WP-2 끝 조건 | `consult.topics[]` 꼴 유지 · `score.py` 0 줄 · `run.py` `KEEP_CONSULT` 에 `zero` · 빈 칸 허용 · after6 다시 채점 0 칸 다름 |
| P1-8 정답 키 · S16 순환 | §6-2 | 기존 키로만 · 칸 값은 기록 열 · S16 을 울쎄라 × 볼처짐 짝으로 |
| P1-9 가름법 · 끝나는 꼴 | §6-3 | after6 §4 답 글 쪽 방식 · 같은 코드 탓 줄 두 회차 이어 남으면 멈춤 |
| P2-1 「말 꼴 지시 0」 범위 | 요약 4 · §2-2 끝 | 「상태 쪽 0 · kinds · fetch 예시는 SPEC-011 계약으로 남김」 |
| P2-2 S15 기준 10 · T9 · T10 | §6-2 S15 기록 · §8 · §9-2 | 기록 열로 · 시나리오 문장 확인에 묶음(넘김) |
| P2-3 이름 일치 값 | WP-1 기록 | 넘김(턴 수 기록) |
| P2-4 안 바뀐 주제 흔들림 | §6-1 기록 · WP-2 | `understand.changed[]` 기록 칸(규칙 아님) · 넘김 |
| P2-5 `current:"n1"` | §1-2 · D4 ④ | 새 id 로 바뀐다 |
| P2-6 T8 재생 통과 꼴 | WP-2 끝 조건 | S15 T8 정답과 같음 |
| P2-7 허브 호출 수 | §6-1 기록 | 넘김(턴당 허브 호출 전 → 후) |
| P2-8 소계 · S15 출처 | §3-3 파일 단위 표 · §6-2 S15 | 파일 단위로 셈(합 142) · 장부 L311 ~ L329 |
| **재검수 r2** | | |
| P1-A R12 통째 지움 → `excluded` 지시 사라짐 | §3-5 R12 · 줄 셈 | R12 「고침」(두 구절만 지움 · `excluded` 문장 남김) · R 지움 3 · 고침 2 |
| P1-B 객체 diff 소비처 | §3-3 `turn.py` 줄 | `:506` · `:514` `changed` = `understand.changed[]` 비지 않음 · `:1211-1213` `new_nodes` = 이번 턴 새로 든 값 · `new_guess` 지움 · `:1248` `_viewing` 과 같이 지움 |
| P1-C after6 다시 채점 불가 | WP-2 끝 조건 | 새 코드로 S03 1 회 → `score.py` 판정 na 0 · 오류 0 |
| P2-1 13 줄 | §1 ⑦ | 14 줄 |
| P2-2 S16 이 지금 코드로도 통과 | §6-1 기록(P2 넘김) | 기준선 결과로 적음(넘김) |
| P2-3 `unmatched` 가 지금 주제 물음에도 참 | §3-4 | `fetch.about` ≠ `"topic"` 더함(1차 출력 칸) |
| P2-4 `kos_block` `changed` | §3-5 끝 | 지움(읽는 곳 0) |
| P2-5 `shown` 문장 | §3-3 | synergy 만 대화 기록 · lists · info 지움(읽는 곳 0) |
| P2-6 기준 18 채점 꼴 | §6-1 기록(P2 넘김) | 실측 리포트에 적음(넘김) |
