# 명동점 상담봇 인수인계서 — 레포 · 데이터 · 매핑 · 띄우기 · 호출

> 개발자용. 「어디에 무엇이 있나 · 명동점 무엇을 썼나 · 어떻게 매핑했나 · 어떻게 띄우고 부르나」 를 한 문서로 본다.
> 기준 = `kknaks/clinic_chat` main `2b6d8c9`(#4) · 허브 stg gold `8f65957f…` · 매핑 JSON v3 sha256 `d21903f5…`.
> 예시 응답은 전부 2026-11-30 실물 호출(로컬 18271 · 허브 stg)에서 뽑아 줄였다. 가격 숫자 · 키 · 세션 id 는 지웠다.
>
> 앱 흐름 · 품질 측정 · 한계의 정본은 앱 레포 [`docs/consult-handover.md`](https://github.com/kknaks/clinic_chat/blob/main/docs/consult-handover.md)(이하 「넘김 문서」)다. 여기서는 되풀이하지 않고 가리킨다.
> 허브 호출(주소 · 도구 · 응답 꼴)은 [`gold-api-guide.md`](../../para/projects/company/procedure-hub/gold-api-guide.md) 를 본다.

## 1. 레포 · 위치

| 무엇 | 어디 | 메모 |
|---|---|---|
| 앱 코드 | GitHub `kknaks/clinic_chat` · `main` `2b6d8c9` | **공개 레포**(가격 · 키 · 데이터 커밋 금지). 상담봇 = `clinic_chat/consult/`(서버 · 턴 · 장바구니 · 최저가). LLM 실행기 = `clinic_chat/llm/`. 프롬프트 = `prompts/consult.json`. 시험 = `tests/`. 같은 레포의 `clinic_chat/web` · `runner` · `batch` 는 앞선 3 열 비교 실험 앱이다(README 앞 절) — 상담봇과 별개 |
| 앱 넘김 문서 | `docs/consult-handover.md` | 한 턴 흐름 · 285 턴 측정 · 한계 · 다음 수 |
| 허브 | GitHub `MediSolveAIDev/PROCEDURE-HUB` · `release/v1.2.0` `c18236e`(#35) | 상담봇이 쓰는 데이터 판 = stg gold `8f65957f…`(`/health` 2026-11-30 확인). 부르는 법은 [`gold-api-guide.md`](../../para/projects/company/procedure-hub/gold-api-guide.md) §2 · §3 |
| 시술 그림 | 허브 레포 `assets/procedure-images/images/`(`mechanism/` · `method/` SVG) | 앱이 `/img/…` 로 내준다(허브 API 는 그림을 안 준다). env `CHAT_IMAGE_DIR` |
| 매핑 JSON v3 | 앱 레포 안 `data/kos/myeongdong-mapping-20261120-v3.json` | **git 제외**(`.gitignore` `data/`). 레포가 공개 전제라 가격 · KOS 원본 값을 커밋하지 않는다. 받는 곳 = 기존 담당자의 로컬 체크아웃 사본(파일 전달). sha256 `d21903f594792c2b94533195e615264c152bdb5d07bf96258898b1ca0d5304be` |
| 모달 문구 JSON | 같은 폴더 `modal-text-661335b6.json` | git 제외. 파일 이름의 8 자 = 매핑 JSON `meta.hub_gold_hash` 앞 8 자다 — 앱이 그 이름으로 찾는다(`modal_text.py:28`). 효과 · 부작용 고객 문장(케이스 코드 키) |
| 옛 매핑 판 | 같은 폴더 `…-20261119.json`(v1) · `…-20261120.json`(v2) | 앱은 읽지 않는다. 비교용 |
| 매핑 다시 만들기 스크립트 | `build_mapping_json_v2.py` · `build_mapping_json_v3.py` 등 | 앞 작업의 git 제외 폴더(`reference/2026-11-19-myeongdong-kos/`)에 있었다. **2026-11-30 로컬에서 찾지 못했다 — 확인 안 됨.** 지금은 JSON 파일 자체가 정본이다 |
| 품질 측정 도구 | 이 레포 `orchestration/work/_archive/procedure-hub/phub-consult-upgrade/quality/` — `run.py`(시나리오 실행) · `score.py`(채점 1.2) · `answers.json`(정답) · `scenarios.json`(24 시나리오) · `QUALITY.md`(기준) | 결과 폴더 `quality/out/` 은 장부에 가격이 들어 git 제외. `run.py` 의 앱 경로 상수는 그때 워크트리를 가리킨다 — 쓰려면 고친다 |
| 설계 문서 | 앞 판 `orchestration/work/_archive/procedure-hub/phub-consult-demo/` — `SPEC-009` ~ `SPEC-012` · 조사 `research-kos*.md` · 매핑 리포트 `mapping-json-v2-report.md` · `mapping-json-v3-report.md` / 이번 판 `…/phub-consult-upgrade/` — `SPEC-013` · `wp1` ~ `wp10-report.md` | 코드 docstring 의 규칙 번호(RC · CO · OP · JS · LC …)는 `SPEC-010` 의 것이다 |
| 회고 | [`log/2026-11-24-phub-consult-demo.md`](../../para/projects/company/procedure-hub/log/2026-11-24-phub-consult-demo.md) · [`log/2026-11-30-phub-consult-upgrade.md`](../../para/projects/company/procedure-hub/log/2026-11-30-phub-consult-upgrade.md) | 왜 지금 구조가 됐나 |

## 2. 명동점 무엇을 썼나

### 2-1. 원천 — KOS 스냅샷 한 번(2026-11-19)

실시간 KOS 연동은 없다. 11-19 에 한 번 받은 스냅샷으로 JSON 을 지었다(앞 판 `_RESUME` §2 11-19 「실시간 KOS 연동 없음(스냅샷)」).

| 받은 것 | 길 | 테넌트 | 근거 |
|---|---|---|---|
| 상품 · 옵션 · 카테고리(+ 시술 · 약품 · 기기) | KOS **내부 API**(로그인 → 테넌트 목록 → 조회) | 명동점(DEMO 테넌트가 아닌 쪽) | `research-kos.md` §1-1 |
| 진료항목 전체 324 | KOS **open API** 진료항목 조회(API 키 → 토큰 교환 → 조회 1 회) | 명동점 키(DEMO 키 안 씀) | `research-kos-item-map.md` §1 |

- 계정 · 키 · 토큰 · 테넌트 id 는 어느 산출물에도 없다(같은 두 문서 머리).
- 내부 API 진료항목 300 = open API 진료항목 id 와 300/300 같다. open API 에만 있는 24 는 상품 옵션에 안 걸린 진료항목이다(`research-kos-item-map.md` §1).

**JSON 에 옮긴 KOS 칸 — 이름만**

| 덩이 | 칸 |
|---|---|
| 진료항목 `items[]` | `kos_item_code`(KOS 원문 코드 = 키) · `kos_item_name` · `kos_procedure`(KOS 시술 묶음) · `kos_machine` · `kos_medicine` · `kos_unit`(용량 — 「300shot」 · 「1cc」 · 「100unit」 …) · `kos_description` · `kos_option_count` · `kos_status` |
| 상품 `products[]` | `product_key` · `title` · `order` · `category_keys` · `is_event` · `closed`(판매 종료) |
| 옵션 `products[].options[]` | `option_key` · `title` · `type`(`single` / `group`) · `count`(회차) · 가격 칸 `price_amount` · `supplied_amount` · `vat_amount` · `event_price` · `additional_prices[]`(`visitor_type` 「이벤트가」 + `amount`) · `taxation` · `description` · `closed` · `display_channels` · `covers`(덮는 진료항목 코드) · group 만 `compositions[]`(`item_code` · `count` · `unit` · `price` · `additional_prices`) |
| 카테고리 `product_categories[]` | `category_key` · `name` · `order` · `opened` · `deleted` · `translations` |

- **첫방문** = 따로 칸이 없다. 앱이 상품 · 옵션 제목의 「[첫방문]」 과 카테고리 「10월 첫방문 이벤트」 로 알아본다(`price.py` `CO3_WORD` · `CO3_CATEGORY`).
- **판매 종료** = 상품 `closed`. 옵션 `closed` 칸은 KOS 응답에 없어 전부 `null` 이다(`research-kos.md` §1-4).
- KOS id(24 자 16진)는 JSON 에 0 개다. 상품 · 옵션 키는 `P001` · `P001-1` 처럼 파일 안 순번이라, KOS 를 다시 받으면 바뀔 수 있다(`mapping-json-v3-report.md` §1 키).

### 2-2. 개수 — 지금 JSON(`d21903f5`) 실물로 셈

| 무엇 | 수 |
|---|---:|
| 진료항목 `items` | 324(전부 `PUBLISHED`) |
| KOS 시술 묶음 `groups` | 131 |
| 상품 `products` | 150(이벤트 64 · 판매 종료 1) |
| 옵션 | 493(single 456 · group 37) |
| 카테고리 | 16 |
| 부위 `sites` | 92(얼굴 53 · 몸 39) |
| 덮는 옵션이 없는 진료항목 | 24(최저가 셈 불가 — `mapping-json-v3-report.md` §2) |
| 최저가 후보에서 빼는 옵션(앱 셈 `price.co_counts`) | 0 원(CO1) 13 · 1년권 / 가입비(CO2) 22 · 첫방문 표지(CO3) 23 — **CO3 는 표지만 하고 빼지 않는다**(§3-4) |

## 3. 어떻게 매핑했나

### 3-1. 단위 · 갈래

매핑 단위는 **KOS 진료항목 1 개**(키 = `kos_item_code`)다. 진료항목마다 허브 코드를 단다(`research-kos-item-map.md` 머리 · 앞 판 `_RESUME` §2 11-19).

```text
KOS 진료항목 ─┬─ 시술  hub.procedure_codes  (PRC — 허브 시술 기준 그대로: 재료·에너지 + 대상 조직 + 원리 · 부위는 시술 아님)
              ├─ 케이스 hub.case_codes      (CAS — 시술 × 부위 일반 케이스 · 얼굴 전체 / 부위 없음 = 그 시술의 부위 빈 케이스)
              ├─ 부위  hub.site_codes + site_tiers{t1,t2,t3} + site_scope
              └─ 제품  hub.products[{code, name, from}]  (PRD — 진료항목의 약물 · 기기 칸으로만 · from = 「구성N」)
고민 ── JSON 에 칸 없음. 허브 concern_candidates 의 케이스 → by_case 색인으로 진료항목에 닿는다(앱 detect.py:5 · :195)
```

**규칙(사용자 결정 11-19 · 앞 판 `_RESUME` §2)**

| # | 규칙 | 근거 |
|---|---|---|
| 1 | 화면 이름은 명동점 KOS 이름. 허브 이름은 원리 설명에만 | `_RESUME` §2 11-19(허브 시술 기준 그대로) |
| 2 | 진료항목명에 든 제품이 먼저(R1) · 국산 = 하이톡스(R2) · A/B 메뉴 = 케이스 1 + 제품 2(R4) · 얼굴 전체 = 부위 빈 케이스(R5) · 이름 다른 제품은 코드 직접(R6) · 얼굴 · 몸 가능 = 1단 얼굴 + 몸(R7) · 제품명은 허브 원본(R8) | `_RESUME` §2 11-19 허브 보강 결정 |
| 3 | 「보톡스」 는 이름표(제품 아님) — 진료항목명 브랜드가 있으면 그 제품, 「앨러간」(회사)이면 그 회사 제품 중 그 시술에 닿는 것이 하나일 때만 | `research-kos-item-map.md` §3 · `research-product-map.md` §1 |
| 4 | 제모 = 레이저 제모 시술 하나 + 부위 · 세라핏 = DCA 지방분해 시술 + 밀리핏 제품 | `research-kos-item-map.md` §2-4 |
| 5 | 부위는 3 단 트리로 정규화(1단 얼굴 / 몸 · 2단 · 3단) · 진료항목마다 부위 범위 7 갈래(특정 부위 154 · 얼굴 전체 109 · 몸 16 · 부위 개념 없음 16 · 어디든 11 · 얼굴 · 몸 가능 9 · 얼굴 일부 9) | `research-kos-site-3tier.md` · `_RESUME` §2 11-19 「부위 범위」 |
| 6 | 허브에 없는 시술 · 제품 · 케이스는 허브 silver 에 더하고 gold 를 다시 지었다(새 제품 21 · 일반 케이스 73 …) | `final-map-silver2-report.md` §1 · §3 |
| 7 | 고민은 케이스에 단다(위층 고민 줄 652 → 0 · 케이스 고민 줄 1,630) | `concern-apply-report.md` §1 |

### 3-2. v1 → v3 무엇이 바뀌었나

| 판 | 파일 | 더한 것 | 근거 |
|---|---|---|---|
| v1(11-19) | `…-20261119.json` | 진료항목 324 + 허브 코드 + `status` · `note` | `final-map-silver2-report.md` |
| v2(11-20) | `…-20261120.json` | 진료항목마다 `options[]`(KOS 옵션 원본 · single 은 하나, group 은 구성 진료항목마다 반복 · `link` · `compositions`) · `groups` · `sites{}`(얼굴 좌표 · 몸 점 목록) · `meta.viewbox` · `face_svg` | `mapping-json-v2-report.md` §1 ~ §3 |
| v3(11-20) | `…-20261120-v3.json` | `products[]` · `product_categories[]` · `items[].option_refs` · `meta.price_rule`. **가격 정본 = `products[]`** — `items[].options` 는 v2 호환으로만 남고 앱은 안 읽는다(`kos_map.py:9`) | `mapping-json-v3-report.md` 요약 |
| v3 다시 지음(11-20 ~ 11-22) | 같은 이름 · sha `94b88022` → `1af2216c` → `8f4e6393` → `63f2d952` → `27f37eaf` → **`d21903f5`** | 허브 gold 를 다시 지을 때마다 meta 해시 · `made_at` 이 바뀌었고, `8f4e6393` 에서 `sites` 71 → 92(대화 부위 · 품음 계산 · `meta.sites_rule`) | 앞 판 폴더 `wp1-report.md:7` · `e2e-fixA-report.md:10` · `adverse-class-report.md:176` · `adverse-class2-report.md:211` · `adverse-class3-report.md:58` |

- 지금 파일의 `meta.hub_gold_hash` 는 `661335b6…` 인데 stg 허브는 `8f65957f…` 다. 앱은 시작은 하고 장부 시작 줄에 `kos_map.hash_mismatch: true` 만 남긴다(`kos_map.py` JS4 · 11-30 실물 확인). 측정(WP-8 ~ 10)도 이 조합으로 했다(`phub-consult-upgrade/wp1-report.md:57` · `wp2-report.md:137`).

### 3-3. JSON 한 줄 꼴

최상위 = `meta` · `items` · `groups` · `sites` · `product_categories` · `products`. 앱 꼴 검사는 `kos_map.py` `check()`(키 · `meta.version == "v3"` · 진료항목 수 · 코드 중복 · 옵션 키 · `type` · `covers` 가 진료항목을 가리키는지) — 하나라도 어긋나면 서버가 안 뜬다.

**`items[]` 한 줄**(실물 `26-USPP-300SHOT` · 가격 숫자 지움 · `options` 는 6 개 중 1 개만)

```json
{
  "kos_item_code": "26-USPP-300SHOT",
  "kos_item_name": "울쎄라피 프라임",
  "kos_procedure": "울쎄라피 프라임",
  "kos_machine": "울쎄라피 프라임",
  "kos_medicine": "해당 없음",
  "kos_unit": "300shot",
  "kos_description": "",
  "kos_option_count": 6,
  "kos_status": "PUBLISHED",
  "site_tiers": {"t1": "얼굴", "t2": "", "t3": ""},
  "site_scope": "얼굴 전체",
  "hub": {
    "procedure_codes": ["PRC-311"],
    "case_codes": ["CAS-3046"],
    "site_codes": ["SITE-007"],
    "products": [{"code": "PRD-401", "name": "울쎄라피프라임", "from": "구성1"}]
  },
  "status": "매핑됨",
  "note": "",
  "options": [
    {"product_title": "[11월 이벤트] 울쎄라피프라임300샷+써마지600샷", "product_is_event": true, "product_closed": false,
     "option_title": "[11월 이벤트] 울쎄라피프라임300샷+써마지600샷", "type": "group", "count": null,
     "price_amount": "<지움>", "supplied_amount": "<지움>", "vat_amount": "<지움>", "taxation": "TAXABLE",
     "additional_prices": [{"visitor_type": "이벤트가", "amount": "<지움>"}],
     "description": null, "closed": null, "display_channels": ["HOMEPAGE"], "link": "group",
     "compositions": [{"item_code": "26-USPP-300SHOT", "count": 1, "unit": {"type": "SHOT", "value": 300.0}, "price": "<지움>", "additional_prices": ["…"]},
                      {"item_code": "26-THM3-600SHOT", "count": 1, "unit": {"type": "SHOT", "value": 600.0}, "price": "<지움>", "additional_prices": ["…"]}]},
    "…"
  ],
  "option_refs": [
    {"product_key": "P016", "option_key": "P016-1"}, {"product_key": "P017", "option_key": "P017-1"},
    {"product_key": "P017", "option_key": "P017-2"}, {"product_key": "P052", "option_key": "P052-1"},
    {"product_key": "P077", "option_key": "P077-2"}, {"product_key": "P123", "option_key": "P123-2"}
  ]
}
```

| 칸 | 뜻 |
|---|---|
| `kos_*` | KOS 원문 그대로(§2-1) |
| `site_tiers` · `site_scope` | 부위 3 단 · 부위 범위 7 갈래(§3-1 규칙 5) |
| `hub.*` | 허브 코드(§3-1). `products[].from` = KOS 구성 몇 번째 약물 · 기기에서 왔나 |
| `status` | 매핑됨 295 · 허브 대상 아님 13(마취 · 팩 · 수액 · 회원권 …) · 매핑됨(제품 확인 필요) 8 · 시술 확인 필요 6 · 매핑됨(확인 필요: BBL 필터) 2 |
| `note` | 판단 메모(29 줄) |
| `options` | v2 호환 — 앱은 안 읽음 |
| `option_refs` | 이 진료항목을 덮는 `products[].options[]` 키(가격은 그쪽에서) |

**짝 덩이 한 줄씩**(실물)

```json
// products[] — 옵션 2 개 중 1 개
{"product_key": "P077", "title": "[첫방문] 울쎄라피 프라임 300샷", "order": 1, "category_keys": ["C16"],
 "is_event": true, "closed": false,
 "options": [{"option_key": "P077-2", "title": "[첫방문] 울쎄라피 프라임 300샷", "type": "single", "count": 1,
              "price_amount": "<지움>", "supplied_amount": "<지움>", "vat_amount": "<지움>", "taxation": "TAXABLE",
              "event_price": "<지움>", "additional_prices": [{"visitor_type": "이벤트가", "amount": "<지움>"}],
              "description": null, "closed": null, "display_channels": ["HOMEPAGE"], "covers": ["26-USPP-300SHOT"]}]}
// groups[]
{"kos_procedure": "울쎄라피 프라임", "items": ["26-USPP-100SHOT", "26-USPP-300SHOT", "26-USPP-600SHOT", "26-USPP-900SHOT", "26-USPPADD-USPP-100SHOT"]}
// sites{} — 키 = 허브 부위 코드
"SITE-007": {"name": "얼굴", "parent_code": "", "region": "face", "shape": "point", "points": [[0.5, 0.4434]], "source": "대표점 · 워커 초안"}
```

- `meta.price_rule`: 옵션 값 = `event_price` 가 있으면 그것, 없으면 `price_amount`. group 구성 줄의 이벤트가는 묶음 합계가 줄마다 반복된 값이라 계산에 안 쓴다(`mapping-json-v3-report.md` §3).
- `sites[].shape` = `point`(21) · `pair`(32 — 좌우) · `list`(39 — 몸, 좌표 없음). 좌표는 얼굴 SVG(`meta.viewbox` 590 × 1060) 기준 비율이다.

### 3-4. 최저가 규칙(앱 `price.recommend()`)

규칙의 정본은 넘김 문서 §1 과 `price.py` 머리 docstring 이다. 요점만:

- 담은 진료항목 · 옵션이 다 든 조합 중 합계 최저 · 두 번째(카드 2 장 · `CHAT_REC_MAX`).
- 뺌: 장바구니 밖 진료항목이 든 group · 판매 종료 · 0 원(CO1) · 1년권 / 가입비(CO2).
- **첫방문(CO3)은 후보에 둔다** — 블록에 「[첫방문]」 이 보이고, 권할지는 상담사(LLM)가 고른다(사용자 결정 11-30 · `phub-consult-upgrade/_RESUME` §2).

### 3-5. 사람 확인이 필요했던 것

| 무엇 | 수 | 근거 |
|---|---:|---|
| 시술 확인 필요(병원 확인) — KS주사 2 · 셀코어 · 이온자임 미백관리 · 라라젯 · 플래티넘PTT | 6 | `final-map-silver2-report.md` §2 |
| 제품 확인 필요(병원 질문) — LED 재생레이저 · 염증주사(트리암) 2 · 마늘 · 멀티비타민 · 백옥 · 신데렐라주사 · 얼굴필러 「수입」 | 8 | 같음 · `_RESUME` §2 11-19 |
| BBL HERO 필터 조합 | 2 | JSON `note` |
| group 구성 줄 이벤트가가 옵션 이벤트가와 다른 상품(KOS 입력 흔적 · 계산 영향 없음) | 4 | `mapping-json-v3-report.md` §3 |

**병원 답을 받았는지는 확인 안 됨** — JSON `status` 는 아직 위 값 그대로다.

### 3-6. 알려진 데이터 구멍

| 구멍 | 무엇이 일어나나 | 근거 |
|---|---|---|
| 같은 이름 진료항목 23 이름 · 66 줄(울쎄라피 프라임 100 · 300 · 600 · 900샷 · 소프웨이브 5 · 슈링크 유니버스 4 …) | 말한 샷 · 회차로 고르지만 안 말하면 화면에 함께 뜬다 | 실물 셈 · 넘김 문서 §3-2 |
| 덮는 옵션 없는 진료항목 24 | 담으면 최저가 카드가 안 나온다 | `mapping-json-v3-report.md` §2 |
| 명동점에 실리프팅 진료항목 0 | 「실리프팅 돼?」 에 명동점 목록이 비고, 답이 밖 이름을 꺼낸 실행이 있었다 | `phub-consult-upgrade/wp4-report.md:90` · `wp9-report.md:60` |
| 허브 제품 칸이 빈 진료항목 33(그중 「허브 대상 아님」 이 아닌 것 20). 11-19 초안의 「허브 제품 없음」 46 종은 v5 에서 새 제품 21 등으로 보강했다 | 모달 · 답 재료에 제품 정보가 없다 | 실물 셈 · `research-kos-item-map.md` 한눈 표 · `final-map-silver2-report.md` §1 |
| 설명(`kos_description`) 채움 15 / 324 · open API 전용 24 는 설명 칸 자체가 없음 | 모달 설명이 비면 케이스 한 줄로 | 실물 셈 · `research-kos-item-map.md` §1 · 앞 판 `_RESUME` §2 11-22 테스트 고침 B |
| KOS 다시 받으면 `product_key` · `option_key` 순번이 바뀔 수 있음 | 옛 장부의 옵션 키가 새 파일과 안 맞는다 | `mapping-json-v3-report.md` §1 |

## 4. 띄우는 법

전제: Python 3(uv) · `claude` CLI 가 **구독으로 로그인**돼 있음(1차 · 3차 LLM 이 둘 다 `claude -p` — API 키가 아니다 · `understand.py` 머리 · `llm/chat_cli.py` 머리).

```bash
git clone <clinic_chat> && cd clinic_chat
uv sync
cp .env.example .env            # 값은 .env 에만 · 커밋 금지
mkdir -p data/kos               # 매핑 JSON · 모달 문구 JSON 을 여기에(전달받은 파일)
CHAT_KOS_MAP=data/kos/myeongdong-mapping-20261120-v3.json \
CHAT_KOS_MAP_SHA=d21903f5 \
CHAT_IMAGE_DIR=<PROCEDURE-HUB>/assets/procedure-images/images \
HUB_REST_URL=<stg gold REST 주소> \
HUB_GOLD_MCP_URL=<stg gold MCP 주소> \
uv run python -m clinic_chat.consult --port 18222     # http://127.0.0.1:18222 → / 가 새 대화로 303
```

- stg 주소는 [`gold-api-guide.md`](../../para/projects/company/procedure-hub/gold-api-guide.md) §2 의 값이다(지금 인증 없음). 기본값은 로컬 허브 `127.0.0.1:18105` 다(`config.py:41-42`).
- 서버는 `127.0.0.1` 에만 묶인다(`server.py` `HOST`). 외부에 열려면 코드를 고쳐야 한다.
- 화면 없이 꼴만 보려면 `CHAT_FAKE_TURN=1`(외부 호출 0 · 가짜 턴).
- 시험: `uv run pytest tests/` → 630 passed · 3 skipped(넘김 문서 §2).

**`.env` 칸 — 상담봇이 쓰는 것만(이름 · 뜻 · 기본값 = `config.py`)**

| 칸 | 뜻 | 기본 |
|---|---|---|
| `CHAT_KOS_MAP` | 매핑 JSON 경로(레포 기준 상대 가능) | 없음 — **비면 시작 실패** |
| `CHAT_KOS_MAP_SHA` | 주면 파일 sha256 이 같아야 시작(앞 8 자 이상이면 앞자리 비교) | 없음 |
| `CHAT_KOS_MAP_ITEMS` | 진료항목 수 검사(0 = 안 함) | 324 |
| `CHAT_IMAGE_DIR` | 그림 폴더. 없으면 그림 칸 숨김 | 옛 로컬 절대 경로 — **배포 env 로 꼭 덮는다**(넘김 문서 §3-3) |
| `HUB_REST_URL` · `HUB_GOLD_MCP_URL` | 허브 gold REST · MCP | 로컬 18105 |
| `CHAT_PORT` | 포트 | 18222 |
| `CHAT_MODEL` · `CHAT_FALLBACK_MODEL` · `CHAT_EFFORT` | 3차 답 CLI 모델 · 대체 모델 · effort | sonnet · haiku · low |
| `CHAT_TURN_TIMEOUT_SEC` · `CHAT_MAX_TURNS` | 한 턴 CLI 시간 한도 · 대화 턴 한도 | 120 · 20 |
| `CHAT_PICK_MODEL` · `CHAT_PICK_EFFORT` · `CHAT_PICK_THINKING` · `CHAT_PICK_TIMEOUT_SEC` | 1차 상담사 호출 모델 · effort · thinking · 시간 한도 | sonnet · low · off · 10 |
| `CHAT_PICK_CONTEXT_TURNS` · `CHAT_PICK_ANSWER_CHARS` · `CHAT_PICK_LIST_MAX` · `CHAT_PICK_ALIASES` · `CHAT_PICK_LIST_CACHE` | 1차 입력에 싣는 앞 턴 수 · 앞 답 글자 · 목록 수 · 별칭 · 목록 캐시 | 2 · 200 · 30 · on · on |
| `CHAT_REC_MAX` | 최저가 카드 수 | 2 |
| `CHAT_DIR` | 장부 자리 | `RUNS_DIR/consult`(= `runs/consult/`) |
| `CHAT_CLI_CWD` | CLI 가 뜨는 고정 폴더(레포 밖) | 사용자 캐시 폴더 아래 `clinic-chat/consult-cli` |
| `CHAT_PROMPT_FILE` | 프롬프트 파일 | `prompts/consult.json` |
| `CHAT_DEBUG_PANEL` | 상담 객체 패널(개발용 · 켜면 SSE `state` 이벤트가 더 나온다) | off |
| `CHAT_DRAWER_MAX` | 드로어 지난 대화 수 | 50 |
| `CHAT_STATE` | 옛 손잡이 — 0.4 부터 새 대화는 늘 켠 상태(`server.py` `SERVER_STATE`) | on |

- `.env.example` 의 `ANTHROPIC_API_KEY` · `TYPESAFE_API_KEY`(Jev) · `JEV_*` · `EVAL_SET_DIR` 등은 앞선 실험 앱 몫이다. 상담봇 켠 턴은 Jev 를 부르지 않는다(README 「상담 0.4」 절).
- 대화 글은 사용자 홈의 Claude CLI 세션 파일에도 평문으로 남는다 — 앱은 지우지 않는다(README 상담 화면 절).
- 로컬 한 사람 전제다. 드로어에 손님 질문 원문이 보이고 대화 주인을 가르는 길이 없다(README 상담 0.3 절).

## 5. 호출 레퍼런스

화면은 HTMX 다 — 응답은 대부분 **HTML 조각**이다. 장부가 서버 상태의 정본이다.

### 5-1. 경로 전부(`server.py` · 11-30 실물 상태 코드)

| 메서드 · 경로 | 요청 | 응답 | 실물 |
|---|---|---|---|
| `GET /` | — | `303` `Location: /c/<conv_id>`(새 대화 id 16 자) | 303 |
| `GET /c/{conv_id}` | 헤더 `HX-Request` 있으면 조각 · 없으면 전체 페이지 | HTML(드로어 · 얼굴 · 진료항목 · 채팅 · 장바구니) | 200 |
| `POST /c/{conv_id}/turns` | 폼 `text`(손님 말) · `viewing`(선택 · 누른 고민 코드) | 턴 조각(말풍선 + `sse-connect="/c/<id>/turns/<n>/events"`). 빈 말 · 턴 한도 · 끝난 대화 · 프롬프트 오류 = `200` + 거절 조각(`data-slot="error-empty"` 등) | 200 |
| `GET /c/{conv_id}/turns/{n}/events` | 헤더 `Last-Event-ID`(이어 받기) | `text/event-stream`(§5-2). 없는 턴 = `204` | 200 |
| `GET /convs?current=<id>` | — | 드로어 목록 조각 | 200 |
| `GET /c/{conv_id}/items?site=<SITE-…>` | `site` 없으면 거름 풂 | 화면 진료항목 조각(그 부위 + 자손). 모르는 부위 = `404` | 200 · 404 |
| `GET /c/{conv_id}/item?code=<kos_item_code>` | — | 진료항목 모달 조각(허브 칸 · 그림 · 효과 · 부작용). 장부 `viewed` 줄. 모르는 코드 = `404` | 200 · 404 |
| `POST /c/{conv_id}/cart` | 폼 `op` = `add` · `del` · `clear` · `line_add` · `line_del` · `code` · `product_key` · `option_key` · `idx` | 장바구니 몸 조각(진료항목 · 옵션 줄 · 최저가 카드). 장부 `cart` 줄. 모르는 코드 = `404` `code` · 그 밖 = `422` `op` / `option` / `not_in_cart` / `idx` | 200 · 404 · 422 |
| `POST /c/{conv_id}/cart/save` | — | `204`. 장부 `cart_saved`(코드 · 최저 조합 옵션 키). 빈 장바구니 = `422` | 204 · 422 |
| `GET /c/{conv_id}/cart/item?code=` | — | 장바구니 진료항목 줄 조각. 모르는 코드 = `404` | 200 |
| `GET /c/{conv_id}/list?concern=<CON-…>` | 여러 개 가능 | 0.3 판 고민 리스트 조각(허브만 · 장부 줄 없음). 메모가 비면 `404` · 그 대화가 본 고민이 아니면 `422` · 허브 오류 `502` | 422(`CON-001` · 그 대화에 고민 없음) |
| `GET /img/{table}/{name}` | `table` = `mechanism` · `method` | SVG · `ETag` · `If-None-Match` 면 `304` | 200 |
| `GET /face-check` | — | 얼굴 좌표 확인 화면(개발용) | 200 |
| `/static/*` | — | htmx · css · js · 글꼴(벤더링 — 고치지 않음) | — |

- `line_add` 의 `product_key` · `option_key` 는 그 진료항목을 덮는 **single · 판매 종료 아닌** 옵션이어야 한다(`price.single_options`). 화면 장바구니의 「옵션 추가」 드롭다운 값이 그것이다.

### 5-2. SSE 이벤트(`turn.py` `run_turn` · `live.py`)

`id: <순번>` · `event: <종류>` · `data:` 줄 여럿(HTML 조각). 턴은 구독자와 무관하게 끝까지 돌고, 끝난 턴도 서버가 살아 있는 동안 다시 받으면 처음부터 다시 준다.

| 종류 | 무엇 | 실물(턴 1) |
|---|---|---|
| `step` | 진행 표지 `data-step` = `understand`(질문을 이해) → `search`(시술 찾기) → `answer`(답 작성) → `list`(목록 정리, `done` 상태) → 끝 표지 | 5 |
| `delta` | 지금까지의 답 글 전체를 마크다운 HTML 로 다시 그린 것(덧붙임이 아니라 교체) | 47 |
| `items` | 화면 진료항목 조각(`#procedure-list` 교체) — 답 글에 나온 명동점 진료항목 이름 일치 | 1 |
| `state` | 상담 객체 패널 — `CHAT_DEBUG_PANEL=on` 일 때만 | 0 |
| `done` | 최종 답 조각(`data-end-state`) | 1 |
| `turn_error` | 오류 조각(`done` 대신) | 0 |
| `close` | 줄기 닫기(`data: close`) | 1 |

### 5-3. 한 대화 — 실물(11-30 · 가격 숫자 지움)

```bash
B=http://127.0.0.1:18271
curl -s -D - -o /dev/null $B/                       # → 303 location: /c/<conv_id>
curl -s --data-urlencode "text=울쎄라 300샷 얼마야" $B/c/<conv_id>/turns   # 한글은 --data-urlencode
curl -s -N $B/c/<conv_id>/turns/1/events             # 13.6 초 · step 5 · delta 47 · items 1 · done 1 · close 1
```

턴 1 `done` 조각(줄임):

```text
<div class="cs-answer" id="answer-1" data-end-state="근거 충족"><div class="cs-md"><p>명동점에서는 울쎄라피 프라임 300샷으로 안내돼요.
[첫방문] 울쎄라피 프라임 300샷은 <가격>원이고, 이벤트가는 <가격>원이에요.
다른 시술과 묶은 구성도 있어요. [오픈] 울쎄라피 프라임 300샷 + 써마지 FLX 300샷은 <가격>원이에요. …
```

턴 1 `items` 조각 머리: `감지된 시술 2종 · 진료항목 8개` · 카드 `article.cs-pcard[data-code="26-USPP-100SHOT"]` …(장부 `consult.screen.codes` 8 개 = 울쎄라피 프라임 100 · 300 · 600 · 900 · 100샷 추가 + 써마지 FLX 300 · 600 · 900).

```bash
curl -s --data-urlencode "text=300샷으로 담아줘" $B/c/<conv_id>/turns
curl -s -N $B/c/<conv_id>/turns/2/events
```

턴 2 = **말 담기**: 1차가 `cart: [{"name": "울쎄라피 프라임", "option": "300샷"}]` 을 냈고, 앱이 이름 → 진료항목 → 옵션(샷 수 일치)으로 `add` + `line_add` 했다. 장부:

```json
{"phase": "cart", "op": "line_add",
 "cart": [{"code": "26-USPP-300SHOT", "lines": [["P077", "P077-2"]]}],
 "rec": {"cards": [[["P077", "P077-2"]], [["P123", "P123-2"]]], "no_pick": [], "no_price": [], "closed_lines": [],
         "filtered": {"CO1": 0, "CO2": 0, "CO3": 0}, "capped": false, "combos": 2}}
```

턴 2 맺는 줄 `consult.cart_chat`: `{"asks": [{"name": "울쎄라피 프라임", "option": "300샷"}], "added": ["26-USPP-300SHOT"], "lines": [{"code": "26-USPP-300SHOT", "key": ["P077", "P077-2"]}], "unresolved": []}` · 답 = 「…담았어요 … 최저가 카드로는 [첫방문] 울쎄라피 프라임 300샷 <가격>원 … 또 다른 카드로 울쎄라피 프라임 300샷 <가격>원」.

**버튼 담기**(화면 카드 · 장바구니와 같은 길):

```bash
curl -s -d op=add      -d code=26-THM3-300SHOT $B/c/<conv_id>/cart                                    # 진료항목만(옵션 0 줄 → rec.no_pick)
curl -s -d op=line_add -d code=26-THM3-300SHOT -d product_key=P111 -d option_key=P111-1 $B/c/<conv_id>/cart
curl -s -d op=line_del -d code=26-THM3-300SHOT -d idx=0 $B/c/<conv_id>/cart
curl -s -d op=del      -d code=26-THM3-300SHOT $B/c/<conv_id>/cart
curl -s -d op=clear    $B/c/<conv_id>/cart                                                             # 장부 rec: null
curl -s -X POST $B/c/<conv_id>/cart/save                                                               # 204 · cart_saved{codes, best_keys}
```

- 옵션 줄 없이 담은 진료항목은 `rec.no_pick` 에 들고 카드에 안 들어간다. 말로 담을 때 샷 · 회차를 안 말하면 이렇게 된다(넘김 문서 §3-2).
- 장부에는 진료항목 코드 · 옵션 키만 남는다 — **가격 숫자는 장부에 없다**(`cart.py` 머리 · JS6). 가격은 화면 조각과 LLM 블록에만 나간다. 단, 답 글(`answer`)에는 LLM 이 말한 가격이 들어 있다.

### 5-4. 장부 `runs/consult/turns.jsonl`(`ledger.py`)

한 파일에 덧붙이기만 한다. 줄 머리 `conv_id` · `phase`.

| `phase` | 언제 | 주요 칸 |
|---|---|---|
| `start` | 턴을 띄우기 전 | `turn` · `asked_at` · `question` · `llm{session_id, mode(new / resume)}` · `prompts.consult_at_start`(프롬프트 보관본 sha) · `consult_state` · `consult_rev`(4) · `kos_map{sha, made_at, hub_gold_hash, hash_mismatch}` |
| `end` | 턴이 끝나면(성공 · 오류 모두) | `answer` · `answer_raw` · `end_state` · `error` · `conv_end` · `timing{first_list_ms, ttft_ms, total_ms, parts{understand_ms, hub_ms, llm_ms, material_ms}}` · `tokens{…, calls[{role: understand / answer, model, ms, input, output, cache_creation, cache_read, thinking}]}` · `llm{model, effort, observed_model, kos_block{codes, lines, chars, figs …}}` · `prompts{version, changed}` · `build`(허브 판) · `llm_user_message`(3차 입력 전문) · `consult{memo, ask, cart_chat, screen{codes, sites, from}, shown{synergy}, understand{model, pick_version, output_raw, parsed, accepted …}, …}` · `items` · `fig` |
| `cart` | 장바구니가 바뀔 때(버튼 · 말 담기) | `op` · `cart[{code, lines[[product_key, option_key]]}]` · `rec{cards, no_pick, no_price, closed_lines, filtered, capped, combos}` |
| `cart_saved` | 「저장」 | `codes` · `best_keys` |
| `viewed` | 모달을 열 때 | `code` · `modal{figs[{table, code, present}], error}` |

- 시작 줄만 있고 맺는 줄이 없는 턴 · 세션이 깨진 대화 · 허브 `gold_hash` 가 바뀐 대화 · 턴 한도에 닿은 대화는 새 턴을 안 받는다(README 상담 화면 절).
- 서버를 다시 띄우면 같은 `conv_id` 로 올 때 장부에서 대화 · 장바구니를 다시 세운다.
- 장부에 손님 말 원문 · 3차 입력 전문 · 답이 남는다 — 공개 레포에 올리지 않는다(`.gitignore` `runs/` · `*.jsonl`).

### 5-5. LLM 호출 두 개

| | 1차 상담사(`understand.py`) | 3차 답(`llm/chat_cli.py`) |
|---|---|---|
| 실행 | `claude -p` · `--no-session-persistence` · 턴 메시지 stdin · `--output-format json` | `claude -p` · 첫 턴 `--session-id` → 다음 턴 `--resume`(대화 세션 유지) · `--max-turns 1` · `--output-format stream-json`(답이 `delta` 로 흐른다) · `--fallback-model` |
| 모델 · effort | `CHAT_PICK_MODEL`(sonnet) · low · thinking 끔 | `CHAT_MODEL`(sonnet) · 대체 haiku · low |
| 실물 관측 모델(11-30) | `claude-sonnet-5-5` | `claude-sonnet-5-5` |
| 시스템 글 | `prompts/consult.json` `pick.rules[]` + 명동점 · gold 이름 목록 | `system_v3` + `kos.rules[]` |
| 입력 | 대화 · 앞 메모 · 화면 진료항목 · 장바구니 · 이번 말 안 명동점 이름 · 이번 말 | 앱 판정 · 허브 자료 · **명동점 블록**(후보 진료항목 전부 · 옵션 · 장바구니 · `recommend()` 최저가 — `kos_block.py`) · 질문 |
| 출력 | JSON `{memo{product, procedure, site, concern}, ask{about, site, concern, question}, cart[{name, option}], out}` | 답 글 + 꼬리(`<<<…>>>` 뒤 근거 줄 · `close:` 줄 — 앱이 떼어 장부로) |
| 실물 턴 1 | 2.8 초 · 출력 101 토큰 | 8.7 초 · 출력 1,032 토큰 · 3차 턴 메시지 56,112 자 |

- 둘 다 도구 없음 · 설정 파일 안 읽음(`--tools ""` · `--setting-sources ""` · `--disallowedTools` · `--strict-mcp-config`) — `llm/cli.py` 의 격리 인자를 같이 쓴다.
- 프롬프트 판(11-30): 파일 `0.6.0-draft` · `pick` `1.1.0-draft` · `kos` `0.10.0-draft`. 대화는 시작 때 읽은 프롬프트 보관본(`CHAT_DIR/prompts/<sha256>.json`)으로 끝까지 돈다 — 프롬프트를 고쳤으면 새 대화로 본다.
- 비용 · 토큰 측정값은 넘김 문서 §2(턴당 약 $0.097 · 95 % 가 3차).

## 6. 한계

넘김 문서 [§3 한계](https://github.com/kknaks/clinic_chat/blob/main/docs/consult-handover.md#3-한계알고-넘김) 를 본다. 한 줄: **화면 = 답 글 이름 일치라 답이 계열 이름 · 줄인 이름 · 뺀 이름을 말하면 화면이 틀리고, 1차가 실행마다 흔들리며, 비용의 95 % 가 3차 입력 크기다.**
