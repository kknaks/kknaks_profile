# 06 영양 주사 장 재검수 2회차

- 검수일: 2026-12-03
- 대상: `book/06-nutrient-iv/` 전체, 특히 `review-ch-06.md` FAIL 6건 · WARN 25건 수정부 및 주변 회귀
- 장 판정: **PASS**
- 집계: FAIL 0건 · WARN 24건(`(초록만 확인)` 고유 출처 24개)
- 기계 검사: `uv run scripts/check.py book/06-nutrient-iv` 1회 실행, 종료 코드 0, 실패 0

## 재검수 범위

- 전체를 처음부터 재대조하지 않고 1회차 FAIL · WARN 수정부를 항목별로 우선 대조했다.
- 직접 회귀 대조한 사실 줄은 6-2 8/8줄, 6-3 3/3줄, 6-4 24/24줄, 6-5 1/1줄, 비교표 4/4행으로 총 40줄이다. 새 SVG 1개를 렌더링해 시각 대조했고 `img/REQUESTS.md` 8줄도 전수 대조했다.
- 수정부의 근거는 식약처 허가사항 4개, DailyMed Infuvite Adult 처방정보, PubMed/PMC 원문 · 초록을 실제로 열어 확인했다.

## 1회차 FAIL 항목별 결과

### F01 · R05 · PASS

- `book/06-nutrient-iv/6-2-thioctic-acid.md:83-90` · 소아 · 청소년 금기, 임부 주의, 수유기 금기, 유리 앨플 절단 경고가 품목별로 추가됐다.
- 근거: 부광치옥타시드주 허가사항 「1. 경고」 · 「6. 임부 및 수유부에 대한 투여」, 식약처, https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200501656
- 회귀: 추가된 문장의 조건 · 대상은 허가사항과 일치한다.

### F02 · R05 · PASS

- `book/06-nutrient-iv/6-4-multivitamin.md:98-105` · 세느비트주사의 비타민 과다증, 중증 고칼슘혈증 · 고칼슘뇨증, 비타민 A/레티노이드 투여 금기가 모두 복원됐다.
- 근거: 세느비트주사 허가사항 「2. 다음 환자에는 투여하지 말 것」, 식약처, https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200410157
- 회귀: 멀티비타주 · 세느비트주사 · Infuvite Adult의 금기가 제품별 하위 목록으로 분리돼 적용 대상이 명확하다.

### F03 · R01 · R12 · PASS

- `book/06-nutrient-iv/6-compare.md:10` · 기존 “정맥 미용 근거 없음” 단정을 제거하고, 보추제 메타분석 결과와 정맥 미용 효과 시점 · 지속의 `확인 필요`를 분리했다.
- 근거: Kucukgoncu S et al., *Obesity Reviews* 2017;18:594-601, https://pmc.ncbi.nlm.nih.gov/articles/PMC5523816/
- 회귀: `6-2-thioctic-acid.md:58-62`와 비교표가 일치하며, 출처가 지지하지 않는 부재 단정이 없다.

### F04 · R01 · PASS

- `book/06-nutrient-iv/6-3-fursultiamine.md:61-62` · “사람 RCT 없음” 단정을 제거하고 인용한 연구를 동물 연구로만 정확히 범위화했다. 인체 RCT 유무는 조건을 섞지 않은 `확인 필요`로 남겼다.
- `book/06-nutrient-iv/6-compare.md:11` · 같은 범위화가 반영돼 본문과 일치한다.
- 근거: Nozaki S et al., PMID 19963160, https://pubmed.ncbi.nlm.nih.gov/19963160/; Huang WC et al., PMID 29966293, https://pubmed.ncbi.nlm.nih.gov/29966293/

### F05 · R01 · PASS

- `book/06-nutrient-iv/6-5-laennec.md:56` · “기미 RCT를 찾지 못했다” 단정을 제거하고, 기미 RCT 유무를 정리한 체계적 문헌고찰을 `확인 필요`로 남겼다.
- 근거: Kong MH et al., PMID 18090035, https://pubmed.ncbi.nlm.nih.gov/18090035/; 후생노동성 태반 주사제 헌혈 제한 자료, https://www.mhlw.go.jp/houdou/2006/08/h0824-3.html
- 회귀: 주변의 갱년기 RCT · 만성 피로 연구 서술에는 변화가 없고, 새 `확인 필요`줄에 사실을 섞지 않았다.

### F06 · R15 · PASS

- `book/06-nutrient-iv/6-4-multivitamin.md:53-59` · 서로 다른 설계를 같은 제품으로 단정하지 않고, 제품별 허가 · 제형 · 비타민 K · 첨가 성분을 라인업 표로 분리했다.
- `book/06-nutrient-iv/6-4-multivitamin.md:93-109` · 금기 · 주의도 멀티비타주 · 세느비트주사 · Infuvite Adult별로 분리했다.
- 근거: 멀티비타주 https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200501613; 세느비트주사 https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200410157; Infuvite Adult https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=f10e7c39-b9ce-4d3b-98e0-891ccb8d0b1a
- 회귀: 1회차에서 제시한 대안(④ 제품별 라인업 표 + ⑦ 제품별 금기 일대일 연결)을 구현했고, 명동점 실제 제품은 여전히 제품 설계와 섞지 않은 `확인 필요`로 남겼다.

## 1회차 WARN 결과

### W01 · R09 · PASS

- `book/06-nutrient-iv/6-3-fursultiamine.md:46` · 푸로티민주 포장정보를 “10 mL × 10 앨플”로 닫고 식약처 허가사항 각주를 달았다.
- 근거: 푸로티민주 허가사항 `포장정보`, https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200713093

### W02 · R02 · WARN 유지

- 원문을 열어 표시를 제거한 각주는 없다. `(초록만 확인)` 고유 출처 24개는 SPEC R02에 따라 계속 WARN이다.
- `book/06-nutrient-iv/6-1-glutathione.md:105-109` · 4개(`sonthalia`, `dilok`, `sarkar`, `aebi`).
- `book/06-nutrient-iv/6-2-thioctic-acid.md:107-110` · 3개(`packer`, `beitner`, `bae`).
- `book/06-nutrient-iv/6-3-fursultiamine.md:99-109` · 11개(`lonsdale`, `nishiura`, `volvert`, `nozaki`, `huang`, `miyanari`, `alinamin`, `suzuki`, `tiev`, `mclaughlin`, `hinze`).
- `book/06-nutrient-iv/6-4-multivitamin.md:126-129` · 4개(`dtb`, `godic`, `ali`, `alangari`).
- `book/06-nutrient-iv/6-5-laennec.md:100-101` · 2개(`kong`, `glazachev`).
- 근거: SPEC-001 §9 R02는 `(초록만 확인)` 각주를 WARN으로 판정하라고 명시한다. 사실 줄과 해당 서지 · 초록의 범위는 어긋나지 않았다.

## 새 그림 · 주변 회귀

- `book/06-nutrient-iv/img/6-1-melanin-switch.svg` · **PASS** · Chrome headless로 1,200 × 720으로 렌더링해 직접 보았다. 그림 글자는 모두 한국어고, 표피 · 멜라닌 세포 · 글루타티온 · 티로시네이스 · 유멜라닌 · 페오멜라닌 · 억제를 명확히 표시한다.
- `book/06-nutrient-iv/6-1-glutathione.md:13,18-20` · **PASS** · 티로시네이스 억제와 유멜라닌에서 페오멜라닌 쪽으로의 경로 전환이 본문 · 캡션 · 그림에서 일치한다.
- `book/06-nutrient-iv/img/REQUESTS.md:1-8` · **PASS** · 요청한 층, 화살표, 글자, 본문 위치, 근거 각주가 실제 SVG와 일치한다.
- 근거: Sonthalia S et al., *Indian Journal of Dermatology, Venereology and Leprology* 2016, PMID 27088927, https://pubmed.ncbi.nlm.nih.gov/27088927/; Aloraini K et al., https://pmc.ncbi.nlm.nih.gov/articles/PMC13580517/

## 나머지 회귀 체크

- **R03 층:** PASS. 수정부에 0-1 밖 층 · 구조 이름이 추가되지 않았다.
- **R04 단위 · 수치:** PASS. 새 포장 정보 10 mL × 10 앨플은 푸로티민주 허가사항과 일치한다.
- **R06 · R07 문체 · 개조식:** PASS. 수정부에 의문문 · 광고어 · 권유문 · 문단형 서술이 없다.
- **R09 확인 필요:** PASS. 새로 바꾼 줄들은 확인하지 못한 조건만 담고 사실을 섞지 않았다.
- **R12 비교표:** PASS. 6-2 · 6-3 · 6-5의 효과 요약이 수정된 항 본문과 일치한다. 6-4 행은 대표 품목인 멀티비타주의 설계 · 금기를 요약해 항 본문과 어긋나지 않는다.
- **R13 범위 · R14 적응증 갈래 · R16 title/hub:** 회귀 없음.

## 완료 조건 판정

- 1단계 기계 검사는 통과했다.
- 2단계 codex 검수는 FAIL 0건으로 PASS이다.
- WARN 24건은 SPEC D13-⑬에 따라 코디가 사용자에게 보이고 장은 진행할 수 있다.
