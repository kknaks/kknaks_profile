# 발주서 — DeepL 튜닝 조사 (read-only 조사)

## 배경
- 통키(interpret-pwa) 실시간 통역 평가. Soniox · GPT · DeepL 비교. 1차(사전 끔)는 끝났다 — DeepL 뜻 맞음 73%(최고) · 시술명 32% · 첫 반응 중앙 5.7초 · 완료 중앙 1.8초 · 광둥어 미지원.
- 2차는 「프롬프트 + 사전」 튜닝. 엔진마다 손잡이가 달라서, DeepL 에서 무엇을 어떻게 바꿀 수 있는지 문서로 전부 확인한다.
- 1차 때 DeepL 은 Voice API(`POST /v3/voice/realtime` → WebSocket) 로 돌렸다. mp3 · source_language_mode fixed · 용어집 · spoken terms · formality 전부 안 넣음. 대상 음성(target_media) 안 받음 — 텍스트만.

## 도구
- **DeepL 문서 MCP `deepl-docs`(https://developers.deepl.com/mcp)를 쓴다.** 도구: `search_deep_l_documentation(query)` · `query_docs_filesystem_deep_l_documentation(command)` — 문서 파일 시스템에서 `ls` · `cat` · `grep` 가능.
  - 세션에 도구가 안 잡혀 있으면 curl 로 직접 부른다(Streamable HTTP, 세션 불필요):
    `curl -s -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' -X POST https://developers.deepl.com/mcp -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"query_docs_filesystem_deep_l_documentation","arguments":{"command":"cat /docs/voice/overview.mdx"}}}'`
  - 응답은 `data: {...}` 줄. `result.content[].text` 가 본문.
- 관련 파일(이미 확인됨): `/docs/voice/*`(overview · voice-api-requirements · understanding-voice-sessions · supported-voice-languages · message-encoding · real-time-voice-quickstart) · `/api-reference/voice/*`(request-session · websocket-streaming · reconnect-session) · `/docs/customize/*`(improving-transcription-with-spoken-terms · spoken-terms-requirements · managing-glossaries · glossaries-in-the-real-world · glossary-v2-vs-v3-endpoints · custom-instructions · using-style-rules · using-style-profiles · using-translation-memories · customizations-for-variants · overview). 이 밖에도 `ls -R /` 로 전수 확인하고 관련된 건 다 읽는다.

## 먼저 읽을 것
- `para/projects/summer-star/interpret-pwa/eval/engine/deepl.md` — 지금 정리(§3 은 12-10 고침)
- `para/projects/summer-star/interpret-pwa/eval/engine/soniox.md` — 비교 기준(context.general/text · terms · translation_terms)
- `para/projects/summer-star/interpret-pwa/eval/scripts/run/engines/deepl.py` · `scripts/config.json` 의 deepl 칸 — 1차 실행기가 실제로 보낸 값

## 이미 찾은 것 (확인하고 틀렸으면 고쳐라)
- Voice 세션 요청 칸: source_media_content_type · message_format · source_language · source_language_mode · target_languages(≤5) · target_media_languages(≤1) · target_media_content_type · target_media_voice · spoken_terms_id(beta) · glossary_id/glossary_ids(≤10, 우선순위) · formality. `context` · `custom_instructions` · `style_id` · `model_type` 는 Voice 에 없다(텍스트 `/v2/translate` 에만).
- **Aure v2**: DeepL 의 음성→음성 번역 모델. 조건 = 대상 음성 요청 + speaker match + 원문 언어 고정 + 언어(en · fr · de · ja · ko · es) + 용어집 없음 + spoken terms 없음. 「더 정확하고 지연이 짧다」고 적혀 있음. 1차는 대상 음성을 안 받아서 Aure v2 가 아니었다.

## 조사할 것 — 항목마다 출처(문서 경로) 필수, 문서에 없으면 「문서에 없음」
1. **모델**: Voice 가 텍스트 번역에 쓰는 모델은 무엇인가 · 고를 수 있나. Aure v2 가 켜지면 **대상 텍스트(target_transcript_update)** 도 Aure v2 결과인가, 음성만인가. 우리 언어쌍(ko↔zh · zh-Hant · ja · en · th, yue 는 미지원 확인)에서 Aure v2 조건을 만족하는 쌍은 무엇인가.
2. **spoken terms(인식 사전, beta)**: 만드는 API · 형식 · 한도 · 언어 · 비용 · Aure v2 와 충돌 · 실시간 반영 방식.
3. **glossary(번역 사전)**: v2/v3 엔드포인트 차이 · 다국어 용어집 · 세션당 10개 · 항목 한도 · Thai 예외 · 띄어쓰기 없는 언어 매칭 한계 · zh-Hant 대상일 때 사전 언어 코드 · 비용.
4. **formality**: 값 · 우리 대상 언어별 지원 여부(ko · ja · zh · zh-Hant · en · th).
5. **세션 한도 · 요금**: 동시 세션 수(1차는 10 으로 가정) · 분당 단가 · 과금 단위(1차 실측: 합계 분 올림) · Pro/Growth 플랜 차이. 문서에 있는 만큼.
6. **두 단계 경로**: Voice 로 원문 전사만 받고(target 없이 가능한가) → `/v2/translate` 에 `custom_instructions`(≤10 × 300자) · `context` · `glossary_ids` · `style_id` · `model_type`(latency_optimized / quality_optimized) 로 번역. 각 손잡이의 언어 제한(특히 custom_instructions 대상 언어 제한) · 비용 · 지연 관련 언급.
7. **그 밖의 손잡이**: Style Profiles · Translation Memories · example documents 등이 Voice 또는 두 단계 경로에 쓸 수 있나.

## 결과물
- 새 파일 `para/projects/summer-star/interpret-pwa/eval/engine/deepl-tuning.md` 하나.
  - 맨 위: **튜닝 손잡이 표** — 행 = 손잡이(모델 · spoken terms · glossary · formality · custom_instructions · context · style · TM …), 열 = Voice 단독 가능 / 두 단계 가능 / 언어 제한(우리 7개 언어 기준) / 비용 / Aure v2 와 같이 쓸 수 있나 / 출처
  - 그 아래 위 1~7 절
  - 끝: **2차 평가에서 DeepL 로 돌릴 수 있는 조건 후보**(예: 사전 끔 · spoken terms · glossary · 둘 다 · Aure v2 · 두 단계) 와 각 조건이 덮는 언어쌍 표 + 「실물로 확인해야 할 것」 목록
- `deepl.md` 는 사실이 틀린 곳만 고치고(고친 줄 보고), 새 파일로 링크를 건다.

## 하지 말 것
- DeepL API 를 실제로 호출하지 않는다(문서 MCP 만). `eval/.env` 를 열거나 키를 출력 · 복사하지 않는다.
- 실행기 · 데이터 · 결과 파일 · 다른 문서를 고치지 않는다. 커밋 · 푸시 금지.
- 공개 레포다 — 개인 정보 · 키 · 회사 내부 값 금지.
- 추측으로 칸을 채우지 않는다. 모든 문서와 보고는 한국어.

## 끝나면
`orchestration/work/tongky/deepl-research-report.md` 에 3~10줄 보고(만든 파일 · deepl.md 고친 줄 · 핵심 발견 · 실물 확인 목록 개수) 후 worker_done.
