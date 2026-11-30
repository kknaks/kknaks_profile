
# 재개 노트 — phub-consult-upgrade (procedure-hub)

**지금**: 마감(11-30) · clinic_chat #4 스쿼시 머지 `2b6d8c9` · 넘김 문서 `docs/consult-handover.md` · 회고 `para/projects/company/procedure-hub/log/2026-11-30-phub-consult-upgrade.md` · 아카이브
**다음**: WP-1 끝 → reviewer_app 검수 → WP-2(브리프에 kos_block 「표지 이름으로 찾음」 · r3 P2) → WP-3(S15 에 T9 · T10 더함) → WP-4

세팅: `scripts/new-work.sh procedure-hub phub-consult-upgrade --workers researcher` · 설정 SSOT `config/projects/procedure-hub.json`
코디handle: `term_16eb6c5e-83f2-4f8b-a5eb-6cadb4b62237` · orca run `run_9da6f72011d5`
코디 워크트리(프로필): `/Users/kknaks/orca/workspaces/kknaks_profile/chat-상담` (branch `kknaksss/chat-상담`)

프로젝트·회고·당시 문서의 탐색은 이 폴더의 작업 목차(`README.md`)가 맡는다.
`sync-work-links.py`로 생성하며, 종료 후에도 프로젝트에서 같은 작업을 찾을 수 있어야 한다.

## 워크트리

- `app`: `/Users/kknaks/orca/workspaces/clinic_chat/phub-consult-upgrade` (branch `kknaksss/phub-consult-upgrade` · base `a21c888` → PR `main`) · `.env` · `data/` 는 메인 체크아웃에서 복사(11-28 · git 제외) · runs/ 는 메인 것 읽기만
- 앱 정본 = `/Users/kknaks/git/clinic_chat` main `a21c888` · 허브 PROCEDURE-HUB release/v1.2.0 · stg gold `8f65957f`
- 앞 작업 정본: `orchestration/work/_archive/procedure-hub/phub-consult-demo/` · 회고 `para/projects/company/procedure-hub/log/2026-11-24-phub-consult-demo.md`

## 1. 지금

- [x] researcher 구조 진단 — 뜻 규칙 27 · 데이터 21 · 입력 36 칸 ✗10(시나리오 0) · 원인 = 1차 출력이 「이번 말」 · 한 주제 = 교집합 · 상태 두 벌 · 「짚지 못했어요」 = FT5 재료 초과(별개) · 실물 16 호출 ≈$0.34
- [x] writer SPEC-013 0.1.0 — 48 줄 지움 15 · 남김 10 · 1차 23 · 앱 ~1,850→~440 · pick 28→17 · 새 시나리오 7(63 턴) · WP 4
- [x] reviewer_doc 검수 FAIL — P1 9(셈 문장 틀림 · 지운 칸 소비처 · 3차 프롬프트 처분 · D4/D7 · 장부 꼴 · 정답 칸 · 멈춤 가름) · `review-spec-013.md`
- [x] writer 고침 1 → 0.1.1(P1 9 · P2 4 · 주제 보기 · D11 talk · 3차 14 줄)
- [x] 재검수 1 FAIL — 새 P1 3(R12 excluded 지시 · 객체 diff 소비처 · WP-2 끝 조건) · `review-spec-013-r2.md`
- [x] writer 고침 2 → 0.1.2(R12 고침 · diff 소비처 데이터 처분 · 끝 조건 S03 1 회)
- [x] 재검수 2 PASS · `review-spec-013-r3.md`
- [x] app WP-1 — rules 28→17 · 입력 · D1~D5 · D11 · 시험 16 · T8 실물: 1차가 t3 에 보톡스를 **더함**(교체 0 · 새 주제 0) · 단 product:PRD-001 로 고름
- [x] app WP-1 고침 1 — D3 gold 기준 넓히기 · 시험 17 · T8 재적용 보톡스 PRD-001 → M1(계열)
- [x] reviewer_app WP-1 PASS(P2 7 · 큰 것 topics 깨지면 다 지움 → WP-2)
- [x] app WP-2 — state.py · site_filter.py 지움 · topics 726→238 · turn 1487→1045 · 상태 쪽 ~810 줄 · pytest 678 passed · S03 1 회 na 0 · 25/33(18 · 20 은 D9 쌓임 탓) · T8: 울쎄라 + 보톡스(M1) t3 유지 · zero.values=[보톡스]
- [x] app WP-2 고침 1 — D9 다시 짓기 · S03 기준 18 0/3→2/3 · 20 0/2→2/2 · 합계 31/33
- [x] reviewer_app WP-2 PASS — 남은 소비처 0 · 뜻 판단 줄 0 · P2 6(큰 것 D10 answered 뜻 바뀜)
- [x] app WP-2 P2 6 닫음 + WP-3 — S14~S20 · S15 = 376daf T1~T10 · 기존 64 정답 64/64 바이트 같음 · gold 8f65957f
- [x] WP-4 1 회 — 192 턴 1400→1274/1410 · 코드 탓 58 칸(1차가 주제 목록을 다르게 냄: 물은 대상을 주제에 넣음 · 앞 주제로 안 돌아감 · 앞 주제 덮음 · 실행마다 다름 기준 6 192→147) · 새 시나리오 93→83/123 · S15 T8/T9 여전히 보톡스 × 볼처짐 = 0 · 턴당 $0.0945 · `wp4-report.md`
- [x] writer SPEC-013 0.1.3 — 새 1(상담 실장) · 4(주제 = 고민 하나) · 5(메모) · 5-1(궁금증 = 질문) · pick 28→18
- [x] 재검수 3 PASS(P2 2 · 넓힘 · 좁힘 · 고민 코드 섞임 꼴엔 정의가 안 닿음 — 측정에서 봄)
- [x] 2 회차 — 멈춤 사고(shrink 성능 · a21c888 에도 같은 길 · 결과 같게 고침 · `test_v08_shrink_perf`) · 192 턴 1232/1410 · 기준 6 129/192 · subjects 빈 턴 160 · bad_shape 5 · 턴당 $0.1042 · `wp4b-report.md`
- [x] 사용자 결정(11-29): 코디 추천(데이터 규칙 · thinking · 주제 좁힘) 폐기 — 5-1 「궁금증 = 메모 안 바꿈」 이 상담사 역할과 어긋났고(정답 키는 맞음) · 1차 규칙 대부분이 앱 일(셈 · 코드 · fetch)
- [x] WP-5 app — pick 18→7 줄 · topics.py 지움 · pytest 632 · 192 턴 1,232→1,082(17~22 뺀 판 989→1,010/1,140) · 새 102→90 · 기준 6 129→165 · S07 87/87 · 턴당 $0.1042→$0.1339(답 호출 · 고민 없는 메모 → 얼굴 220 목록) · 부위 · 시술 쌓임 · 기준 17~22 는 주제 구조 전제 · `wp5-report.md`
- [x] 사용자 「추천으로」(11-29): 메모 네 칸(고민 더함) · 목록 = 이번 대상(ask) 기준 · 비면 메모 · 기준 17~22 메모 꼴 채점(다른 워커 · 기대값 그대로)
- [x] 채점 0.7(`score-memo-report.md`) — 17~22 메모 · 목록 · 점 · 기대값 그대로 · 1 회차 1274→1282 · 2 회차 1232→1245 · WP-5 1082→1224 · after6 원본 장부 없음(0.6 값 옮김) · 서지 않음 3 · WP-6 은 대체 읽기로 채점됨
- [x] WP-6 — 메모 네 칸 · 목록 = ask · 192 턴 0.6 1,056(17~22 뺀 968) · 0.7 1,232(2 회차 0.7 1,245 · WP-5 0.7 1,224) · 새 81 · $0.1218 · 기준 1 128 ↑ · 기준 7 45 ↓(점 = ask 부위) · S14 「같이」 → ask 새 대상만 · S20 뺌 → ask 에 뺀 것 · `wp6-report.md`
- [x] 사용자(11-29): 채팅 상담 기본 흐름(알아듣기 → 찾기 → 추천 · 설명 · 가격 → 화면 = 답이 추천한 것) + 중간 다른 고민 · 시술 대응 · 테스트를 채팅 상담 기준으로 다시(옛 내부 동작 기준 걷어 냄) · 상품 담기 = 담은 진료항목 든 상품 중 최저가(밖 진료항목 든 상품 제외 · 지금 recommend() 재사용)
- [x] 채점 1.0(`score-chat-report.md`) — 손님 기준 1 · 2 · 3 · 4 · 51~56 · 같은 장부 1 회차 841/858 · 2 회차 827/858 · WP-5 826/863 · WP-6 861/870 · 담기 C01~C04(8 턴 · 기대 = recommend()) · 한계: 큰 목록 화면에 기준 1 너그러움 · 화면에 장바구니 없어 담기는 답 글로만 · C01 기대 최저 = 첫방문 상품(사용자 결정 대기)
- [x] WP-7 — 화면 = 답이 말한 진료항목 · 앱 목록 길 · ask_axis 걷어 냄 · 말 담기 → cart.apply · 285 턴 $0.1185 · 화면 평균 9.2 · 코디 1.0 채점: 192 턴 816/870(WP-6 1.0 861/870) · 새 168/171 · 담기 C 126/138 · 실패 = 타이트닝 답이 BBL 하나만(울쎄라 · 써마지 빠짐) · 「300샷 담아줘」 도 no_pick(최저가 카드 0) · 안 물은 부작용 먼저 · consult.shown 칸 겹침 · `wp7-report.md`
- [x] 사용자(11-30): WP-8 승인 · 첫방문 이벤트 상품 = 최저가 후보에 다 둠(고르는 건 상담사 · CO3 그대로)
- [x] WP-8 app — 원인 = 고민 칸이 효과 이름(타이트닝) 못 풂(verify.py:21) + 블록 진료항목 앞 30 자름(kos_block.py:146) · 말 담기 옵션 · screen · 1.0: 기준 1 168→184/198 · 4 19→25/30 · 192 턴 816/870→831/863 · $0.1185→$0.1043 · 남음 = 기준 23 그대로(다음 수 kinds safety_always) · 풀페이스필러 채점 판단 · 답이 합계 스스로 더함 2 · `wp8-report.md`
- [x] WP-9 app — kinds 에서 safety_always 뺌(turn.py:950-957) · 기준 23 255→262/267 · 54 18/18 · $0.1025 · 1.1 192 턴 834→822/863(기준 1 167→162 · 2 77→69 · 55 48→45 = 1차가 이름 줄 「X (= 별칭)」 째 베껴 못 풂 → 「명동점에 없음」 · S10 about 흔들림) · C02 〈가격〉 = 두 번째 카드 total(앱 값 · 채점이 안 받음) · `wp9-report.md`
- [x] WP-10 app — verify.resolve 표기 벗김(verify.py:68-96) · stg 이름 줄 994 전부 풀림 · S03 T3 기준 2 0/3→2/3 · 「하지 않는 시술」 0 · $0.0970 · 디스크 부족으로 run 3 12 대화 끊김 → 그것만 채운 합본 `out/wp10-after-20261130-1157-full` · `wp10-report.md`
- [!] 남은 늘 지는 턴(세 판 공통): S13 · S04 입꼬리 주름 → 답이 「필러」 일반 이름(명동점 진료항목 이름 안 말함) · S20 T2 · S05 T3 「빼줘」 뒤 답이 뺀 것 이름을 말해 화면에 남음 · S14 T2 다한증
- [x] 채점 1.2(`score-12-report.md`) — 51 이 카드 total(장부 cart → recommend() 다시 부름) 받음 · 192 턴 그대로 · 담기 C 51 24/24 · 바뀐 턴 5 = C02 T2 · ⚠ 앱 장부가 앱 워커 scratchpad 에 있어 지워지면 1.1 판정으로 돌아감(마감 때 옮길 곳 확인)
- [x] 채점 1.1(`score-11-report.md`) — 묶음 줄기 이름(GROUP_STEM 19 · 매핑) · WP-7 816/870 그대로 · WP-8 831→834/863 · 엉뚱한 답 붙은 턴 0 · 남은 풀페이스필러 실패 = 답이 「필러」 계열 이름만
- 측정 판 사본: `quality/`(앞 작업에서 복사 · answers gold 8f65957f · `out/` · `*.jsonl` git 제외 — 장부에 가격 듦)
- [!] §9-1 ⚑ 정답 확인은 WP-3 때 사용자
- [ ] SPEC 뒤: 검수 → 사용자 리뷰 → 코드 WP → 실측(192 턴 + 새 말투 · 같은 gold · 정답표 · 채점 판 · 기준선 after6 99.3%) · 멈춤 기준 시작 때 박기
- [ ] 최저가 탐색: 뜻 확인 대기(진단 뒤) — 이미 있는 것 = SPEC-010 D-16 `price.py recommend()`(고른 옵션 줄 · 같은 회차 집합 덮기). 후보 뜻: 옵션 자동 탐색 · 회차 넘나들기 · 대체 진료항목 · D-18 묶음 · 할인 섞기 범위
- [!] 같이 볼지 미정: 넘긴 목록 6(`review-spec-012-final.md` §5) · 비용 $0.087(안전 늘 싣기) · 허브 `upper=auto` · J30~33

## 2. 결정 (SoT)

| 날짜 | 결정 | 근거 |
|---|---|---|
| 2026-11-30 | 한계 적고 마감 · 개발자에게 넘김 · PR #4 스쿼시 머지 · 배포 없음 | 사용자 「한계 적고 마감 하자 이제 개발자한테 넘겨야해」 |
| 2026-11-30 | WP-10 = 이름 풀이 「(= 별칭)」(데이터) · 채점 1.2 = 카드 total 도 매핑 값 | 사용자 「응 그렇게 가자」 |
| 2026-11-30 | WP-9 = 안 물은 안전 kinds 에서 뺌(자료는 실음) · 답 합계 = 카드 값만 · 채점 1.1 = 묶음 이름 기대에 진료항목 이름도 맞음 | 사용자 「응 그렇게 하자」 |
| 2026-11-30 | WP-8 = 답 재료 명동점 후보 다 · 말 담기 옵션(샷 · 회차) · 칸 이름 `screen` · 첫방문 이벤트 상품도 최저가 후보(상담사가 고름 · 새 규칙 0) | 사용자 「응 그렇게 하자 · 첫방문은 상담사가 고를거야 일단 다 노출」 |
| 2026-11-29 | **채팅 상담 기본 흐름 · 화면 = 답이 추천한 진료항목 · 테스트 = 채팅 상담 품질 기준(옛 내부 동작 기준 17~22 · 2 · 3 · 4 · 6 · 7 걷어 냄 · 정답 진료항목은 그대로) · 담기 최저가 = 담은 진료항목 든 상품 중 최저 · 밖 진료항목 든 상품 제외** | 사용자 「채팅으로 상담 받는 플로우가 어려워 · 테스트가 이상하게 짜여서 · 상품 담기도 같이」 · 「응 그렇게 하고」 |
| 2026-11-29 | **상담 = 상품 추천 · 시술 설명 · 가격.** 주제 구조 폐기(topics · 고민 칸 · current · fetch 규칙). 1차 = 상담사 역할만 · 대화 + 이번 말로 **메모(상품 · 시술 · 부위) 최신화** + 묻는 것. 규칙 계산(셈 · 코드 · 허브 매개변수 · kinds 갈래)은 1차에서 뺀다 · 앱 = 데이터만. SPEC-013 주제 구조 대체 · WP-5 로 바로 | 사용자 「상담사 역할만 하라고 · 주제로 꼭 해야 해 · 내용을 최신화만 해 주면 되는데 규칙 계산 한다고 별 지랄」 · 「응」 |
| 2026-11-28 | 해법(「1차가 선택 전체」)부터 가지 않고 지금 구조의 문제 · 원인을 먼저 진단한다 · read-only 조사 워커 1 · 1차 호출 소량 실물(30 안쪽) | 사용자 「뭐가 문제인지 왜 문제인지를 파악해서 개선」 · 「응 조사하고 와」 |
| 2026-11-28 | **판단은 LLM 이 한다** — 앱의 뜻 규칙(27 · 표지 낱말 · 「?」 · 교체/얼림/되돌림/넓힘 갈래 · 11-23 규칙 포함)을 걷어 내고, 1차가 지금 상태를 보고 바뀐 상태 전체(더함 · 바꿈 · 뺌 · 물음만 · 주제)를 낸다. 앱은 데이터 확인(코드 있나 · 명동점 몇 개 · 0 이면 앞 목록 + 까닭)만. 상태는 한 벌. 리포트 §7 정할 것은 이 원칙으로 닫음(사용자에게 다시 묻지 않음) | 사용자 「판단은 ai 가 하라니까 · 규칙을 많이 두고 세부적으로 두니까 llm 판단이 안 되는 거」 |
| 2026-11-28 | **SPEC-013 0.1.2 승인 · 코드 진행** · 시나리오 S14 ~ S20 문장 그대로 + S15 에 실물 T9 · T10 더함(코디 추천) | 사용자 「응 진행하자」 |
| 2026-11-28 | D3 = gold 목록 기준 같은 이름 가장 넓은 값으로(하나만 낸 좁은 값도) — 이름 같음 = 데이터 · 옛 pick 규칙 4 대체 | 코디(WP-1 미결 1 · SPEC §2-1) |
| 2026-11-28 | 측정 사본 `quality/` 경로 상수만 고침 허용(채점 로직 0 줄): A = 앱 워크트리 · silver = 허브 메인 체크아웃 `data/medallion/silver`(c18236e = gold 8f65957f · 읽기만) — 옛 `silver-model/` · `phub-consult-demo` 워크트리는 없음 | 워커 질문 · 코디 |
| 2026-11-28 | D9 = 주제 sites 를 매 턴 주제 칸(site + concern 허브 부위)으로 다시 지음 · 쌓지 않음(상태 한 벌) | 코디(WP-2 미결 0) |
| 2026-11-28 | 2 회차 측정 중 앱 멈춤(CPU 98% · 105/261 뒤 TimeoutError · material.shrink 길 짐작) → 실행 무효 · 원인 먼저(앞 턴 이어 재현) · 성능 버그면 동작 그대로 고침 허용 → 2 회차 다시 1 회 · 동작 바꿈이면 보고 | 워커 질문 · 코디 |
| 2026-11-28 | **1차 = 명동점 상담 실장**(부품 「이해 단계」 아님) · **주제 = 손님이 풀고 싶은 고민 하나(부위 + 고민)** · 시술 · 제품 · 효과 = 그 고민을 푸는 조건 · **궁금증(시술 · 원리 · 부작용 · 가격) = 이번 답 질문(subjects · kinds) · 메모 안 바뀜** · 규칙 아니라 정의로 | 사용자 「상담사의 역할은 머야 · 주제가 머야 · 궁금증은 · llm 이 답 주는 게 어려워?」 |
| 2026-11-28 | ⚑ 추천대로: S15 T9 = 울쎄라 + 보톡스 @볼 꼭 있음 · T10 = T9 그대로 · **T8 도 T9 꼴로 올림** · 부위 없는 보톡스 · 필러 = 몸 묶음 포함 · 이후 같은 꼴 결정은 추천대로(묻지 않음) | 사용자 「응」 |
| 2026-11-28 | 진단 실물 호출 허브 = stg 공개 GET(`api-stg-csp…/procedure-hub/gold` · health gold `8f65957f` 코디 확인) · 프로세스 env 로만 · `.env` 안 고침 | 워커 질문 · 코디(안내서 §2 · 인증 없음) |

## 3. 발주 (살아 있는 것만)

| 워커 | handle | task_id | dispatch_id | 브리프 | 상태 |
|---|---|---|---|---|---|
| researcher(구조 진단) | `term_9aaea7c2-b326-41f5-9cf2-63aa6c06fbdc` | `task_7ff122e17f67` | `ctx_416ee599aa56` | `phub-consult-upgrade-research-brief.md` | 완료 · retained(11-28) |
| writer(SPEC-013 · 같은 터미널 재사용) | `term_9aaea7c2-b326-41f5-9cf2-63aa6c06fbdc` | `task_e35dc2be6110` | `ctx_d6e7bf0f8701` | `phub-consult-upgrade-write-brief.md` | 완료(11-28) |
| reviewer_doc(SPEC-013) | `term_eae71ae0-a35f-40fd-967f-a4e54ff6f92a` | `task_fecfa7064ed3` | `ctx_fc4f740add98` | `phub-consult-upgrade-review-doc-brief.md` | 완료 FAIL(11-28) |
| writer(SPEC-013 고침 1) | `term_9aaea7c2-b326-41f5-9cf2-63aa6c06fbdc` | `task_34f951b7ef25` | `ctx_b943af660278` | `spec-013-fix1-instructions.md` | 완료(11-28) |
| reviewer_doc(재검수 1) | `term_eae71ae0-a35f-40fd-967f-a4e54ff6f92a` | `task_885dbeae7cc0` | `ctx_748035dc3234` | `spec-013-rereview1-instructions.md` | 완료 FAIL(11-28) |
| writer(고침 2) | `term_9aaea7c2-b326-41f5-9cf2-63aa6c06fbdc` | `task_933303cc19dd` | `ctx_dc537872eada` | `spec-013-fix2-instructions.md` | 완료(11-28) |
| reviewer_doc(재검수 2) | `term_eae71ae0-a35f-40fd-967f-a4e54ff6f92a` | `task_b987d4364bf7` | `ctx_f5db862a34d1` | `spec-013-rereview2-instructions.md` | 완료 PASS(11-28) |
| app(WP-1) | `term_f3808de9-368c-4c4f-9cac-aeb93a26daf1` | `task_1c56252b9dd5` | `ctx_3d04f4d77443` | `phub-consult-upgrade-app-brief.md` | 완료(11-28) |
| app(WP-1 고침 1) | `term_f3808de9-368c-4c4f-9cac-aeb93a26daf1` | `task_79addadfb4e6` | `ctx_cbe1997b084b` | `wp1-fix1-instructions.md` | 완료(11-28) |
| reviewer_app(WP-1) | `term_65baeeea-5637-4710-838d-e845c0a19749` | `task_ae918c5f8f53` | `ctx_01f22a488b48` | `phub-consult-upgrade-review-app-brief.md` | 완료 PASS(11-28) |
| app(WP-2) | `term_f3808de9-368c-4c4f-9cac-aeb93a26daf1` | `task_f83e526c0fe4` | `ctx_c3de4bf17554` | `wp2-task.md` | 완료(11-28) |
| app(WP-2 고침 1) | `term_f3808de9-368c-4c4f-9cac-aeb93a26daf1` | `task_4c54f52b5929` | `ctx_72f102223f30` | `wp2-fix1-instructions.md` | 완료(11-28) |
| reviewer_app(WP-2) | `term_65baeeea-5637-4710-838d-e845c0a19749` | `task_da9a4d821fdc` | `ctx_ad37410059ff` | `review-wp2-task.md` | 완료 PASS(11-28) |
| app(WP-2 P2 + WP-3) | `term_f3808de9-368c-4c4f-9cac-aeb93a26daf1` | `task_d4f659dc904e` | `ctx_125422326bcb` | `wp3-task.md` | 완료(11-28) |
| app(정답 고침 + WP-4) | `term_f3808de9-368c-4c4f-9cac-aeb93a26daf1` | `task_b6a14eece062` | `ctx_6941f269c687` | `wp4-task.md` | 완료(11-28) |
| writer(SPEC 0.1.3) | `term_486d3635-eb74-443e-a311-48fd442bca55` | `task_752560ef516f` | `ctx_1d2150081f10` | `spec-013-fix3-instructions.md` | 완료(11-28) |
| reviewer_doc(재검수 3) | `term_64961a29-a2b0-4b5f-9ff1-c83cc7851b14` | `task_db705b577cc7` | `ctx_f3eda6c06424` | `spec-013-rereview3-instructions.md` | 완료 PASS(11-28) |
| app(0.1.3 + 2 회차) | `term_f3808de9-368c-4c4f-9cac-aeb93a26daf1` | `task_e08dc11cf26e` | `ctx_ed0621b898d6` | `wp4b-task.md` | 완료(11-28) · 멈춤 |

## 4. 산출물

- 리포트: `research-consult-structure.md`(11-28) · `SPEC-013-consult-topic-update.md`(0.1.0)

## 5. 이력 (최신이 위)

- `2026-11-28` SPEC-013 0.1.0 받음 · 검수 발주
- `2026-11-28` SPEC-013 발주(사용자 「응 · 주제만 계속 업데이트」)
- `2026-11-28` 구조 진단 리포트 받음 · 코디 대조
- `2026-11-28` slug 생성 · 구조 진단 조사 발주
