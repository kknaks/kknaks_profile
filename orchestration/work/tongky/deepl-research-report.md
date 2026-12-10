# DeepL 튜닝 조사 보고 (2026-12-10)

- **만든 파일**: `para/projects/summer-star/interpret-pwa/eval/engine/deepl-tuning.md` — 손잡이 표(12행) · §1~7 · 2차 조건 후보 표(A~F′, 방향별) · 실물 확인 목록. DeepL 문서 MCP 만 썼고 API 는 호출 안 함.
- **deepl.md 고친 줄**: 32행(glossary — 세션당 최대 10 · 태국어는 ko→th · th→ko 둘 다 불가로 정밀화) · 40행(「미확인」 → 12-10 확인 + deepl-tuning.md 링크) · 59행(올림 = `/v2/usage` 기간 사용량 기준, 세션마다인지는 문서에 없음) · 60행 추가(STT 분 / STS 분 별도 단위).
- **핵심 1 — Aure v2**: 문서상 「음성 대상에만」 쓴다. 대상 텍스트도 Aure v2 인지는 문서에 없다. 언어 조건을 맞추는 우리 방향은 ko↔ja · ko↔en 4개뿐이고, spoken terms 나 glossary 와는 같이 못 쓴다. 발주서와 다른 점: glossary 조건은 세션 전체가 아니라 「음성 대상에 걸린 것」 기준이다.
- **핵심 2 — spoken terms**: 언어당 목록 하나에 **총 300자**(beta)다. eval 한국어 시술명 240개는 1,488자라 약 5배 넘는다. 넣을 이름을 골라야 한다.
- **핵심 3 — glossary**: th · yue 가 glossary 언어 목록에 없어 덮는 방향은 8개다. zh-Hant 대상 사전 코드는 API 참조(`zh-Hant` 가능)와 안내 문서(`zh` 만)가 서로 다르다.
- **핵심 4 — 두 단계**: custom_instructions 대상 제한 = `style_rules` 키(우리 언어 중 yue 만 ✗) · context 는 과금 안 됨 · 지연 수치는 문서에 없음. 텍스트 번역 언어 표에 Cantonese(YUE)가 있어 **ko→yue 는 두 단계로 가능성 있음**(대상으로 되는지 실물 확인 필요).
- **문서에 없음**: Voice 텍스트 번역 모델 · 분당 단가 · 동시 세션 수 · 언어별 formality 목록(`/v3/languages` 로만 확인) · 대상 없는(전사만) 세션 가능 여부.
- **실물 확인 목록**: 12개(deepl-tuning.md §9).
