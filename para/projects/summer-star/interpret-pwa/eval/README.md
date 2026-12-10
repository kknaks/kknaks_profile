# 번역 평가 자료

## 입력 원본

| 파일 | 내용 |
|---|---|
| [ko-sentences.json](raw/ko-sentences.json) | 한국어 174문장과 이름표 240개 |
| [ko-directions.json](raw/ko-directions.json) | 문장별 말하기 디렉션 174행 |
| [ko-translations.json](raw/ko-translations.json) | 6개 언어 번역 초안과 사전 확인 후보 8건 |

## 검수 결과

| 결과 | 위치 |
|---|---|
| 2026-12-09 국가·언어별 검수 보고서 | [보고서](review/report.md) |
| 문장·사전 후보 검색 화면 | [검수 화면](review/review.html) |
| 전체 문장과 디렉션을 연결한 검수 데이터 | [전체 JSON](review/all-reviews.json) |
| 사전 업데이트 후보와 출처 | [후보 JSON](review/dictionary-candidates.json) |
| 원문 모델·제품 식별 확인 사항 | [원문 확인](review/source-issues.json) |
| 한국 원제품의 영문명 식별 보조 자료 | [제품 식별](review/product-identities.json) |
| 입력 연결·발화 변환 정합성 | [입력 검사](review/integrity.json) |
| 결과 1,044행·출처 참조·원본 보존 정합성 | [결과 검사](review/validation.json) |

검수 화면은 결과 JSON의 표시용 사본이다. 입력 원본과 언어별 검수 JSON의 관계 및 검증 한계는 보고서에서 확인한다.

## 언어별 근거와 판정

| 시장 | 결과 |
|---|---|
| 중국 본토 | [zh.json](review/zh.json) |
| 대만 | [zh-Hant.json](review/zh-Hant.json) |
| 홍콩·광동어 | [yue.json](review/yue.json) |
| 일본 | [ja.json](review/ja.json) |
| 영어권 — 미국·영국 중심 | [en.json](review/en.json) |
| 태국 | [th.json](review/th.json) |

## 확인 불가 처리

| 파일 | 내용 |
|---|---|
| [unverified.json](check/unverified.json) | 확인 불가 226칸 · 이유 · 사용자 결정(이름 109 · 문장 55) |
| [decisions.json](check/decisions.json) | 수정본(revised/)에 넣을 결정 정본 — 고정 표기 86 · 뜻 번역 23 · 원문 수정 3 · 열린 질문 1 |

## 확정본 (2026-12-09)

| 파일 | 내용 |
|---|---|
| [ko-sentences.json](data/ko-sentences.json) | 한국어 174문장 확정 |
| [ko-directions.json](data/ko-directions.json) | 디렉션 174행 확정 |
| [ko-translations.json](data/ko-translations.json) | 6개 언어 번역 확정 — 확인 불가 결정 + 검수 수정 권장·오역 반영. 바뀐 내역은 [revised/changes.json](revised/changes.json) |
