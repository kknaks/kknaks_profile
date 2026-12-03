# 06 영양 주사 장 검수

- 검수일: 2026-12-03
- 대상: `book/06-nutrient-iv/` 전체
- 장 판정: **FAIL**
- 집계: FAIL 6건 · WARN 25건(초록만 확인한 각주 24건 + 공개 출처로 닫을 수 있는 `확인 필요` 1건)
- 기계 검사: `uv run scripts/check.py book/06-nutrient-iv` 1회 실행, 종료 코드 0, 실패 0

## 출처 대조 범위

- 항 본문의 사실 줄(표 행 포함, `확인 필요` 줄 제외) 210줄 중 160줄을 허가사항 원문 · 공식 문서 · 논문 원문/초록과 직접 대조했다.
- 항별 직접 대조: 6-1 30/41줄, 6-2 33/43줄, 6-3 29/38줄, 6-4 37/50줄, 6-5 31/38줄이다.
- 우선 대조 대상은 ① 원리 · ② 닿는 층 · ⑤ 단위 · ⑥ 효과 · ⑦ 부작용 · 금기의 수치와 단정 문장이다. 나머지 50줄은 각주 연결 · 문서 존재 · 항 내부 일치만 확인했다.
- 고유 출처 45개의 접근성을 확인했다. 필리핀 FDA 각주의 기재 URL(`https://www.fda.gov.ph/?p=2129`)은 403을 반환했지만, 같은 기관의 공식 PDF(`https://www.fda.gov.ph/wp-content/uploads/2019/07/FDA-Advisory-No.2019-182.pdf`)를 열어 내용을 대조했다. 따라서 이 각주를 “열지 못함”으로 판정하지는 않았다.
- 명동점 매핑 원본 `/Users/kknaks/git/clinic_chat/data/kos/myeongdong-mapping-20261120-v3.json`을 열어 `title` · `hub`를 전수 대조했다. 6-1~6-5 모두 일치했다(R16 PASS).

## FAIL

### F01 · R05 · 티옥트산 허가사항의 경고 누락

- `book/06-nutrient-iv/6-2-thioctic-acid.md:80` · **FAIL** · ⑦의 금기 · 주의에 부광치옥타시드주 허가사항의 명시적 경고인 “유리 앨플 절단 시 유리파편 혼입, 특히 어린이 · 노약자 주의”가 없다.
- 근거: 부광치옥타시드주 허가사항 「1. 경고」, 식약처 의약품안전나라, https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200501656
- 고칠 방향: ⑦에 유리 앨플 절단 경고를 추가하고, 임부는 사용 경험이 적어 상담 후 투여를 결정하며 수유기에는 투여하지 않는다는 품목별 주의를 분리해 적는다.

### F02 · R05 · 세느비트주사의 중대 금기 누락

- `book/06-nutrient-iv/6-4-multivitamin.md:85` · **FAIL** · 세느비트주사를 제품으로 다루면서도 해당 품목의 금기인 중증 고칼슘혈증 · 고칼슘뇨증 및 이를 일으킬 수 있는 질환/장애가 누락됐다. 세느비트주사의 비타민 과다증 금기도 제품별로 분명히 적히지 않았다.
- 근거: 세느비트주사 허가사항 「2. 다음 환자에는 투여하지 말 것」 3)~5), 식약처 의약품안전나라, https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200410157
- 고칠 방향: 제품별 금기를 분리해 세느비트주사의 중증 고칼슘혈증/고칼슘뇨증 · 비타민 과다증 · 비타민 A/레티노이드 병용 금기를 모두 적는다.

### F03 · R01 · R12 · 비교표의 “정맥 미용 근거 없음” 단정을 각주가 지지하지 않음

- `book/06-nutrient-iv/6-compare.md:10` · **FAIL** · 6-2 ⑥에 “정맥 미용 근거 없음”을 단정했지만, 인용한 Kucukgoncu 메타분석은 1일 300~1,800 mg, 8~52주의 알파리포산 체중 감량 연구를 평가한 문서이며 “정맥 미용 연구가 없다”는 체계적 검색 결론을 제공하지 않는다. 항 본문 `6-2-thioctic-acid.md:58-59`는 나타나는 때 · 지속을 `확인 필요`로 남겼으므로 비교표와도 어긋난다.
- 근거: Kucukgoncu S et al., *Obesity Reviews* 2017;18:594-601, https://pmc.ncbi.nlm.nih.gov/articles/PMC5523816/
- 고칠 방향: 비교표도 본문처럼 `확인 필요`로 남기거나, 정맥 미용 연구를 체계적으로 검색해 부재를 명시한 고찰을 단다.

### F04 · R01 · 푸르설티아민 사람 피로 RCT 부재 단정을 인용 논문이 입증하지 않음

- `book/06-nutrient-iv/6-3-fursultiamine.md:61` · **FAIL** · “사람에서 푸르설티아민 · TTFD 피로 RCT는 찾지 못했다”는 부재 단정에 Nozaki 쥐 수영 실험과 Huang 생쥐 운동 연구만 달려 있다. 두 동물 논문은 해당 사람 RCT의 부재를 입증하지 못한다.
- `book/06-nutrient-iv/6-compare.md:11` · **FAIL** · 비교표에도 같은 부재 단정을 같은 동물 논문으로 재사용했다.
- 근거: Nozaki S et al., *Nutrition Research* 2009, PMID 19963160, https://pubmed.ncbi.nlm.nih.gov/19963160/; Huang WC et al., *Nutrients* 2018, PMID 29966293, https://pubmed.ncbi.nlm.nih.gov/29966293/
- 고칠 방향: “이 항에서 확인한 피로 효능 연구는 동물 연구다”로 범위를 줄이거나, 인체 RCT 부재를 명시한 체계적 문헌고찰을 인용한다.

### F05 · R01 · 기미 RCT 부재 단정을 각주가 입증하지 않음

- `book/06-nutrient-iv/6-5-laennec.md:56` · **FAIL** · “기미에 대한 사람 태반 추출물 RCT는 찾지 못했다”에 달린 Kong RCT는 갱년기 증상 · 피로를 평가한 연구이고, 일본 후생노동성 문서는 태반 주사제가 기미 · 주름 · 여드름에 쓰인다는 사실만 적는다. 둘 다 기미 RCT의 부재를 입증하지 못한다.
- 근거: Kong MH et al., *Menopause* 2008, PMID 18090035, https://pubmed.ncbi.nlm.nih.gov/18090035/; 후생노동성 태반 주사제 헌혈 제한 자료, https://www.mhlw.go.jp/houdou/2006/08/h0824-3.html
- 고칠 방향: 기미 RCT 부재를 명시한 체계적 문헌고찰을 달거나 `확인 필요`로 남긴다.

### F06 · R15 · 설계와 금기가 다른 종합비타민 제품을 한 항에서 혼합

- `book/06-nutrient-iv/6-4-multivitamin.md:34-55` · **FAIL** · 멀티비타주(비타민 12종 · K 없음), 세느비트주사(대두 레시틴 포함 · K 없음), Infuvite Adult(2바이알 · K 포함)는 성분 구성 · 제형 · 금기가 다른데 한 항에 혼합됐다.
- `book/06-nutrient-iv/6-4-multivitamin.md:85-95` · **FAIL** · 제품별 금기가 같은 목록에 섞여 있어, 실제 명동점 제품이 `확인 필요`인 상태에서 어떤 금기가 해당하는지 비전공 독자가 구분하기 어렵다.
- 근거: 멀티비타주 허가사항 https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200501613; 세느비트주사 허가사항 https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200410157; Infuvite Adult 처방정보 https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=f10e7c39-b9ce-4d3b-98e0-891ccb8d0b1a
- 고칠 방향: 우선 명동점 실제 제품을 확인해 그 제품의 성분 · 허가 · 금기를 중심으로 쓴다. 세 제품을 모두 교육하려면 D4에 따라 서로 다른 설계를 항으로 나누거나, 적어도 ④의 제품별 라인업 표와 ⑦의 제품별 금기 표로 일대일 연결한다.

## WARN

### W01 · R09 · 공개 허가사항으로 닫을 수 있는 `확인 필요`

- `book/06-nutrient-iv/6-3-fursultiamine.md:46` · **WARN** · 푸로티민주 앨플 용량은 해당 품목의 의약품안전나라 `포장정보` “10 mL × 10앨플”로 닫을 수 있다.
- 근거: 푸로티민주 허가사항, 식약처 의약품안전나라, https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200713093
- 고칠 방향: `확인 필요` 줄을 “포장정보는 10 mL × 10앨플이다”로 바꾸고 허가사항 각주를 단다.

### W02 · R02 · `(초록만 확인)` 각주 24개

- `book/06-nutrient-iv/6-1-glutathione.md:105-109` · **WARN** · 4개(`sonthalia`, `dilok`, `sarkar`, `aebi`)가 초록만 확인된 출처다.
- `book/06-nutrient-iv/6-2-thioctic-acid.md:104-107` · **WARN** · 3개(`packer`, `beitner`, `bae`)가 초록만 확인된 출처다.
- `book/06-nutrient-iv/6-3-fursultiamine.md:98-108` · **WARN** · 11개(`lonsdale`, `nishiura`, `volvert`, `nozaki`, `huang`, `miyanari`, `alinamin`, `suzuki`, `tiev`, `mclaughlin`, `hinze`)가 초록만 확인된 출처다.
- `book/06-nutrient-iv/6-4-multivitamin.md:112-115` · **WARN** · 4개(`dtb`, `godic`, `ali`, `alangari`)가 초록만 확인된 출처다.
- `book/06-nutrient-iv/6-5-laennec.md:100-101` · **WARN** · 2개(`kong`, `glazachev`)가 초록만 확인된 출처다.
- 근거: SPEC-001 §9 R02는 `(초록만 확인)` 각주를 WARN으로 판정하라고 명시한다. 해당 PubMed 서지 · 초록은 열어 대조했다.
- 고칠 방향: 원문을 열 수 있는 문서는 원문 대조 후 표시를 제거하고, 열 수 없는 문서는 현재 표시를 유지한다.

## 나머지 체크

- **R03 층:** PASS. ① · ②에 쓴 층/구조 이름은 혈관 · 근육 · 피하지방으로 0-1의 12개 이름 범위 안이며 허가 투여 경로와 일치한다.
- **R04 단위 · 수치:** 대조한 수치는 허가사항/초록과 일치했다. 명동점 매핑에 표시된 단위가 없어 “1회”로 적은 줄도 매핑 원본과 일치했다.
- **R06 · R07 문체 · 개조식:** PASS. 의문문 · 광고어 · 권유문 · 문단형 서술을 발견하지 못했다.
- **R08 그림 요청:** `img/REQUESTS.md:1-8`의 6-1 멜라닌 경로 요청은 `6-1-glutathione.md:13,18-20`과 일치하고, 근거 `sonthalia`의 티로시네이스 억제 · 페오멜라닌 방향 전환 범위 안이다. 현재 실제 SVG가 없고 요청만 남아 있으므로, 그림 생성 후 한국어 글자 · 화살표 방향 · 멜라닌 색 표현을 R08로 재검수해야 한다.
- **R10 목차:** PASS. 다섯 항의 원리는 영양 주사 장과 어긋나지 않는다.
- **R11 칸 경계:** F06을 제외하면 큰 경계 오류는 없다.
- **R12 비교표:** F03 · F04 외의 표 요약은 항 본문과 일치했다.
- **R13 범위:** PASS. 가격 · 이벤트 · baseline 제외 항목은 없다.
- **R14 적응증 갈래:** PASS. 미용 · 피로 · 갱년기 등은 `그 밖의 쓰임`으로 분리되어 있다.
- **R16 title · hub:** PASS. 모든 title은 baseline 토큰과 일치하고 hub는 매핑 합집합(PRC-008 · 010 · 012 · 013 · 020, 6-5의 `라엔넥` 포함)과 일치한다.

## 완료 조건 판정

- 1단계 기계 검사는 통과했다.
- 2단계 codex 검수는 FAIL 6건으로 통과하지 못했다.
- 집필 워커가 FAIL을 고친 뒤 기계 검사부터 재실행해야 한다. WARN 25건은 SPEC D13-⑬에 따라 코디가 사용자에게 보이되, FAIL 수정과 독립적으로 관리한다.
