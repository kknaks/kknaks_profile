# 발주서 — Soniox 설정 대조 · 튜닝 조사 (read-only 조사)

## 목적 두 가지
1. **우리가 맞게 했나** — 1차 평가 실행기와 통키 운영 코드가 Soniox 를 문서대로 쓰고 있는지 대조한다(틀렸거나 빠진 설정 · 더 나은 값).
2. **튜닝 방법** — 2차(프롬프트 + 사전) 에서 Soniox 로 바꿀 수 있는 손잡이를 전부 문서로 확인한다.

## 배경
- 통키(interpret-pwa) 실시간 통역 평가. Soniox · GPT · DeepL 비교. 1차(사전 끔) 결과 Soniox: 뜻 맞음 61% · 시술명 24% · 수치 76% · 첫 반응 중앙 4.1초 · 완료 중앙 0.6초 · 회당 $0.0002(실제 청구는 추정의 약 2배 — 토큰 과금).
- 1차는 context 를 통째로 뺐다(사전 끔). 운영 통키는 context 에 상황 설명 + 인식 사전 + 번역 사전을 넣는다.

## 도구
- **Soniox 문서 MCP `soniox-docs`(https://docs.soniox.com/api/mcp/mcp)** 를 쓴다. 도구: `soniox_search_docs` → `soniox_read_page` · `soniox_read_section` · `soniox_docs_toc` · `soniox_docs_summary`(`soniox_full_docs` 는 최후 수단).
  - 세션에 도구가 안 잡혀 있으면 curl 로 직접(Streamable HTTP):
    `curl -s -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' -X POST https://docs.soniox.com/api/mcp/mcp -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"soniox_search_docs","arguments":{"query":"context translation_terms"}}}'`
    (인자 이름은 먼저 `tools/list` 로 확인)

## 읽을 것 — 대조 대상
- 평가 실행기: `para/projects/summer-star/interpret-pwa/eval/scripts/run/engines/soniox.py` · `scripts/config.json` 의 `soniox` 칸 · `eval/engine/soniox.md`
- 통키 운영 코드: 레포 `/Users/kknaks/git/toy_pr2/interpret-pwa` — `back/app/service/interpret/soniox.py` · `langs.py` · `back/app/service/glossary.py` · 사전 시드 · `back/tests/test_context.py`
  - ⚠ 로컬 체크아웃이 낡았을 수 있다(로컬 HEAD = #10 사전 .6, 운영은 시드 .11 · #13~#15 이후). `git fetch` 만 하고(체크아웃 · 머지 · 수정 금지) `git show origin/main:<경로>` 로 최신을 읽는다. 어느 sha 를 읽었는지 적는다.

## 조사할 것 — 항목마다 출처(문서 URL/경로) 필수, 문서에 없으면 「문서에 없음」
A. 대조 (실행기 · 운영 각각 「문서와 같음 / 다름 / 빠짐」 표)
  - 모델(stt-rt-v6 가 최신인가 · 다른 실시간 모델) · 오디오 형식 · 번역 설정(one_way · 대상 언어) · `language_hints` · `language_hints_strict` · 엔드포인트 감지(`enable_endpoint_detection` · `max_endpoint_delay_ms` · `endpoint_sensitivity`) · 끝 처리(finalize · 빈 프레임) · 화자 분리 · 언어 식별
  - 중국어 번체(zh-Hant) · 광둥어(yue) 를 zh 로 보내고 OpenCC 로 바꾸는 우리 방식이 문서상 맞나 — 번체 · 광둥어 출력을 직접 지원하는지
  - 태국어 · 일본어 등 7개 언어(ko · zh · zh-Hant · yue · ja · en · th) 지원 여부(인식 · 번역 각각)
B. 튜닝 손잡이
  - `context` 구조 전부: `general`(key/value) · `text` · `terms` · `translation_terms` — 각각 무엇에 영향(인식/번역) · 형식 · 한도(8,000 토큰 맞나) · 권장 작성법 · 예시 · 언어별 주의
  - 운영 통키가 각 칸에 무엇을 넣고 있는지(코드 기준 요약 — 실제 사전 값 나열은 하지 말고 칸별 개수 · 형식만)
  - 그 밖의 정확도 손잡이(모델 옵션 · 커스텀 어휘 · 문맥 갱신 등 문서에 있는 것 전부)
  - 비용: context 토큰이 회당(세션당) 매번 과금되나 · 단가 · 1차 「실제 청구 ≈ 추정 2배」 의 원인으로 볼 만한 문서 근거
  - 지연에 영향 주는 설정(엔드포인트 · 부분 결과)
C. 2차 조건 후보: 끔(1차) / 프롬프트만(general · text) / 인식 사전만(terms) / 번역 사전만(translation_terms) / 전부 — 조건별로 바뀌는 칸 · 예상 비용 · 「실물로 확인해야 할 것」

## 결과물
- 새 파일 `para/projects/summer-star/interpret-pwa/eval/engine/soniox-tuning.md`
  - 맨 위: ① 대조 표(설정 × 문서 · 실행기 · 운영 · 판정) ② 튜닝 손잡이 표(손잡이 × 영향 · 형식 · 한도 · 비용 · 출처)
  - 그 아래 A · B · C 절, 끝에 「고쳐야 할 것 후보」(실행기 · 운영 각각, 고치지는 말고 목록만) + 「실물로 확인해야 할 것」
- `soniox.md` 는 사실이 틀린 곳만 고치고(고친 줄 보고), 새 파일로 링크.

## 하지 말 것
- Soniox API 를 실제로 호출하지 않는다(문서 MCP 만). `.env` 를 열거나 키를 출력 · 복사하지 않는다.
- 실행기 · 운영 코드 · 데이터 · 결과 파일을 고치지 않는다. interpret-pwa 레포는 fetch 외에 손대지 않는다. 커밋 · 푸시 금지.
- 공개 레포다 — 개인 정보 · 키 · 회사 내부 값 · 사전 원문 대량 복사 금지.
- 추측으로 칸을 채우지 않는다. 모든 문서와 보고는 한국어.

## 끝나면
`orchestration/work/tongky/soniox-research-report.md` 에 3~10줄 보고(만든 파일 · soniox.md 고친 줄 · 대조에서 다른 곳 수 · 핵심 발견 · 실물 확인 목록 개수) 후 worker_done.
