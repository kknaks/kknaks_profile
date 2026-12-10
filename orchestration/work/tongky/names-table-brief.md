# 발주서 — 시술명 언어별 정답 표기 표 (names-table)

## 목표
`para/projects/summer-star/interpret-pwa/eval/check/names-by-lang.json` 1개를 만든다. 기계 채점이 ko→X 시술명을 판정할 기준이다. **확정 번역에서 실제로 쓴 표기를 뽑는 일**이다 — 새 번역을 지어내지 않는다.

## 입력 (읽기 전용)
- `eval/data/ko-sentences.json` — 174문장, 문장마다 `names`(한국어 이름) · `forms`. 이름 목록 `eval/raw/ko-sentences.json` 의 `names`(240).
- `eval/data/ko-translations.json` — 확정 번역 6개 언어(zh · zh-Hant · yue · ja · en · th).
- `eval/check/decisions.json` — fixed_names(고정 영문 표기 86 · memo 의 「사용 가능 / 사용 안 함」) · meaning_names(뜻 번역 23).
- 형식: `eval/scripts/README.md` 「시술명 표」 절.

## 만드는 법
- 문장마다, 그 문장의 `names` 각각에 대해 6개 언어 확정 번역문 안에서 **그 이름을 옮긴 표기**를 찾는다(예: 「제오민」 → zh 번역문의 「Xeomin」 또는 「思奥美」).
- 이름 × 언어마다 `accepted` = 여러 문장에서 쓰인 표기를 모은 목록(중복 제거). fixed_names 는 notation 과 memo 「사용 가능」 현지명을 포함, 「사용 안 함」 표기는 넣지 않는다. meaning_names 는 번역문에 쓴 뜻 표현(예 수액 → 点滴)을 넣는다.
- 번역문에서 그 이름에 해당하는 표기를 찾을 수 없으면(문장에서 이름이 빠졌거나 대명사 등) 그 (문장, 이름, 언어)를 `missing[]` 에 적고 지어내지 않는다.
- 각 항목에 근거 문장 ID 목록(`sentences`)을 붙인다.

## 출력 형식
```json
{"version": "names-by-lang-1", "source": "data/ko-translations.json(확정)", "names": [
  {"name": "제오민", "lang": "zh", "accepted": ["Xeomin"], "sentences": ["F-012", "P-019"]}],
 "missing": [{"sentence_id": "…", "name": "…", "lang": "…", "why": "…"}]}
```

## 완료 조건
- 174문장의 (이름, 언어) 자리 전부가 `names` 의 accepted 로 덮이거나 `missing` 에 있다(셈 표를 보고서에).
- accepted 의 모든 표기가 실제로 해당 근거 문장 번역문 안에 문자열로 있다(스스로 검사 · 결과 보고).
- decisions.json 「사용 안 함」 표기가 accepted 에 0.

## 금지
`check/names-by-lang.json` 말고 다른 파일 수정 금지(특히 data · check 의 기존 파일 · scripts). 유료 API · commit/push 금지.

## 보고
`orchestration/work/tongky/names-table-report.md` — 이름 수 · 언어별 자리 수 · missing 수와 예 · 검사 결과.
