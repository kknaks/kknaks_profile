# handover-report — 명동점 상담봇 인수인계서(writer · 2026-11-30)

- 산출: `para/projects/company/procedure-hub/consult-bot-guide.md`(새 · 6 절) · `README.md` 지도 한 줄(gold-api-guide 아래).
- 실물 호출 1 회: 임시 워크트리(`clinic_chat` origin/main `2b6d8c9` · detached) · 포트 18271 · 허브 stg gold `8f65957f` · 대화 1(「울쎄라 300샷 얼마야」 → 「300샷으로 담아줘」) + `server.py` 경로 14 전부 1 회 이상 — 끝나고 서버 내림 · `worktree remove --force` 완료(사용자 체크아웃 status 깨끗).
- 공개 grep: 가격 꼴(콤마 숫자 · N원) 0 · 키 · 토큰 · UUID · 이메일 · 전화 0 · 병원 실명 · 테넌트 env 이름 · 로컬 절대 경로 0.
- 코드 · 데이터 · 허브 고침 0 · 커밋 · push 0.
- 확인 못 한 것 3(아래 §3) — 문서에 「확인 안 됨」 으로 적었다.

## 1. 근거 목록

| 문서 절 | 근거 |
|---|---|
| §1 레포 · 위치 | `git -C ~/git/clinic_chat` origin/main `2b6d8c9` 파일 목록 · `.gitignore` · `gh repo view`(PUBLIC) · PROCEDURE-HUB `release/v1.2.0` `c18236e` · stg `/health`(gold `8f65957f`) · `modal_text.py:28` · `data/kos/` 실물 sha256 |
| §2-1 원천 | `phub-consult-demo/research-kos.md` §1 · `research-kos-item-map.md` §1 · `mapping-json-v3-report.md` §1 · `price.py` 머리(CO3) |
| §2-2 개수 | 매핑 JSON `d21903f5` 실물 셈(python) · `price.co_counts()`(앱 모듈로 실행) |
| §3-1 규칙 | 앞 판 `_RESUME` §2 11-19 행(허브 시술 기준 · 허브 보강 결정 R1~R8 · 부위 범위) · `research-kos-item-map.md` §2 · §3 · `research-product-map.md` §1 · `research-kos-site-3tier.md` · `final-map-silver2-report.md` §1 · §3 · `concern-apply-report.md` §1 · `detect.py:5` · `:195` |
| §3-2 v1 → v3 | `final-map-silver2-report.md` · `mapping-json-v2-report.md` §1 ~ §3 · `mapping-json-v3-report.md` · sha 사슬 = 앞 판 `wp1-report.md:7` · `e2e-fixA-report.md:10` · `adverse-class-report.md:176` · `adverse-class2-report.md:211` · `adverse-class3-report.md:58` · `kos_map.py:9` · JS4 + 실물 시작 줄 `hash_mismatch: true` |
| §3-3 꼴 | 실물 `items[26-USPP-300SHOT]` · `products[P077]` · `groups` · `sites[SITE-007]`(가격 칸 「<지움>」) · `kos_map.py` `check()` |
| §3-4 최저가 | 넘김 문서 §1 · `price.py` 머리 · upgrade `_RESUME` §2 11-30(WP-8 첫방문) |
| §3-5 · §3-6 | `final-map-silver2-report.md` §2 · `mapping-json-v3-report.md` §2 · §3 · 넘김 문서 §3-2 · upgrade `wp4-report.md:90` · `wp9-report.md:60` · 실물 셈(같은 이름 23 / 66 · 제품 빈 33 · 설명 15) |
| §4 띄우기 | `config.py`(기본값 줄) · `.env.example` · `server.py` `HOST` · `main` · README 상담 절 · 실물 기동 명령(18271) |
| §5 호출 | `server.py` 경로 전부 · `turn.py` `run_turn` · `live.py` · `cart.py` `apply` · `price.single_options` · `ledger.py`(phase 다섯) · `understand.py` `args` · `llm/chat_cli.py` `chat_args` · `prompts/consult.json` 판 · 실물 SSE · 장부 줄 |
| §6 한계 | 넘김 문서 §3 링크 |

## 2. 실물 호출 결과(요약)

| 경로 | 상태 |
|---|---|
| `GET /` | 303 |
| `GET /c/<id>` | 200 |
| `POST /c/<id>/turns` | 200(빈 말 = 200 + `error-empty` 조각) |
| `GET /c/<id>/turns/<n>/events` | 200 · 턴 1: step 5 · delta 47 · items 1 · done 1 · close 1(13.6 초) · 턴 2: delta 26 |
| `GET /convs` | 200 |
| `GET /c/<id>/items` | 200 · 모르는 부위 404 |
| `GET /c/<id>/item` | 200 · 모르는 코드 404 · 장부 `viewed` |
| `POST /c/<id>/cart` | add · line_add · line_del · del · clear 200 · 모르는 코드 404 · 나쁜 op · 옵션 422 |
| `POST /c/<id>/cart/save` | 204 · 빈 장바구니 422 |
| `GET /c/<id>/cart/item` | 200 |
| `GET /c/<id>/list?concern=CON-001` | 422 |
| `GET /img/mechanism/MEC-051.svg` | 200 |
| `GET /face-check` | 200 |

- 말 담기 확인: 턴 2 `consult.cart_chat.added = [26-USPP-300SHOT]` · `cart` 줄 `line_add` P077-2 · 카드 2.
- 두 LLM 모두 관측 모델 `claude-sonnet-5-5`.
- 중간에 한 번 `line_add` 가 422 였다 — 내 셸(zsh) 단어 나눔 실수로 키가 비어 간 것. 값을 바로 넣어 다시 불러 200 확인(앱 문제 아님).

## 3. 확인 못 한 것

1. **매핑 JSON 다시 만들기 스크립트**(`build_mapping_json_v2.py` · `v3.py` · `build_v5.py` 등)는 git 제외 `reference/2026-11-19-myeongdong-kos/` 에 있었다고 리포트가 말하지만, 11-30 지금 로컬(`~/orca/workspaces` · `~/git` 깊이 6)에서 찾지 못했다. 문서에 「확인 안 됨 · 지금은 JSON 이 정본」 으로 적었다. 코디가 어디 있는지 알면 §1 표 한 줄을 고치면 된다.
2. **병원 확인 6 + 8 + 2 줄의 답을 받았는지** — JSON `status` 가 그대로라 「확인 안 됨」.
3. **매핑 JSON · 모달 JSON 을 개발자에게 어떻게 넘길지**(전달 경로) — 브리프에 없어 「기존 담당자 로컬 사본을 파일로 전달」 로만 적었다. 정해지면 §1 표 「받는 곳」 칸을 고친다.

- 무관 · 이미 있던 것: 매핑 JSON `meta.hub_gold_hash`(`661335b6`) ≠ stg(`8f65957f`) → 시작 줄 `hash_mismatch: true`. 측정 때부터 같은 조합이라 고치지 않고 문서 §3-2 에 적었다.
