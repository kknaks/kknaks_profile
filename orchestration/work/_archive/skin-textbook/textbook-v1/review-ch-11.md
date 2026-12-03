# 11 그 밖의 에너지 장 검수

## 판정

- **FAIL**
- 기계 검사: `uv run scripts/check.py book/11-other-energy` 종료 코드 0, 실패 0.
- 수동 검수: FAIL 1건, WARN 5건.
- 완료 조건: SPEC §10 2단계를 통과하지 못했다. F01을 고친 뒤 1단계부터 재검사해야 한다.

## 출처 대조 범위

- `11-1-platinum-ptt.md`: 각주가 붙은 사실 줄 38/38개를 대조했다.
- `11-2-cryocell.md`: 각주가 붙은 사실 줄 27/27개를 대조했다.
- `index.md`: 각주가 붙은 사실 줄 5/5개를 대조했다.
- `11-compare.md`: 비교표 2/2행을 항 본문과 대조했다.
- 고유 출처 14종을 모두 열었다. PMC 4580730은 PMC 웹 화면이 reCAPTCHA를 보여 Europe PMC 전문 XML로 같은 논문 전문을 확인했다. `(\uCD08\uB85D\uB9CC \uD655\uC778)` 7종은 PubMed 서지·초록만 대조했다.
- 명동점 매핑 원문을 열어 `hub`와 진료항목 단위를 대조했다. `11-1` = `[플래티넘PTT]`, `11-2` = `[PRC-554, 크라이오셀]`로 본문과 일치했다.

## 지적

### F01 · FAIL · R01/R05/R11 · 임상시험 제외 기준을 금기·병용 금지로 배치함

- 위치: `book/11-other-energy/11-1-platinum-ptt.md:91`, `book/11-other-energy/11-1-platinum-ptt.md:103`, `book/11-other-energy/11-compare.md:9`.
- 무엇: Paithankar 논문에서 여드름 전신약, 경구 레티노이드, 최근 12개월의 IPL·레이저 치료는 시험군 제외 기준이다. 논문은 이를 플래티넘PTT나 금 입자 치료의 금기 또는 같이 받으면 안 되는 시술로 정하지 않았다. 문장을 `금기`와 `같이 받으면 안 되는 시술` 칸에 두면 제외 기준을 임상 금기로 읽히게 한다.
- 근거: Paithankar DY et al., *J Invest Dermatol* 2015, PMC4580730, Methods의 “Key exclusion criteria”. https://pmc.ncbi.nlm.nih.gov/articles/PMC4580730/ · 전문 대조용 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4580730/fullTextXML
- 고칠 방향: 91행과 103행, 비교표의 해당 구를 금기·병용 금지의 근거로 쓰지 않는다. 필요하면 `효과` 칸에 연구 제한으로 적거나 삭제하고, 금기·병용 금지는 제조사 IFU나 허가사항을 구할 때까지 `〔확인 필요〕`로 남긴다.

### W01 · WARN · R01/R11 · 추적 시점이 없는 설문 결과를 `지속`으로 배치함

- 위치: `book/11-other-energy/11-2-cryocell.md:61`.
- 무엇: 초록은 추적 설문에서 부종 70%, 홍반 50%의 개선 응답을 받았다고만 적고 추적 시점을 주지 않는다. 현재 문장은 수치 자체는 맞지만 크라이오셀 효과의 `지속`을 보여 주지 못한다.
- 근거: Murray TN et al., *Lasers Surg Med* 2024, PMID 37661604 초록. https://pubmed.ncbi.nlm.nih.gov/37661604/
- 고칠 방향: 전문에서 추적 시점을 확인해 같이 적거나, 이 문장을 `지속`의 근거로 쓰지 않는다.

### W02 · WARN · R09 · 공개 제조사 출처로 닫을 수 있는 `제조사` 확인 필요

- 위치: `book/11-other-energy/11-2-cryocell.md:48`, `book/11-other-energy/11-compare.md:10`.
- 무엇: SJ Global 공식 사이트에 `CRYOCELL` 제품 페이지가 있고, 본문의 이차 출처도 `SJ Global’s Cryocell`이라고 적는다. 따라서 제조사 부분은 공개 출처로 닫을 수 있다. 다만 정확한 모델명·품목허가 번호·등급은 해당 페이지만으로 닫히지 않는다.
- 근거: SJ Global 공식 `CRYOCELL` 제품 페이지. http://sjglobal.net/ko/portfolio/cryocell/ · Korean-Electronics 제품 소개. https://korean-electronics.com/tag/cryocell/
- 고칠 방향: `제조사: SJ Global`을 공식 출처와 함께 분리해 적고, 나머지 식별·허가 항목만 `확인 필요`로 남긴다.

### W03 · WARN · R01/R02 · 크라이오셀 핵심 사양의 출처가 판매사 등록 페이지에 그침

- 위치: `book/11-other-energy/11-2-cryocell.md:12-15`, `book/11-other-energy/11-2-cryocell.md:37`, `book/11-other-energy/11-2-cryocell.md:43-45`, `book/11-other-energy/11-2-cryocell.md:86`, `book/11-other-energy/11-compare.md:10`.
- 무엇: TradeKorea 페이지는 Grand Medix를 `Trading Company`로 표시한 판매 등록이다. -10 °C, 40,000 Dalton, 핸드피스 2개, 이온 도입 등은 페이지 문구와 일치하지만 제조사 IFU·공식 사양서가 아니다. 공식 SJ Global 페이지는 냉각·온열·중주파·냉온 전기자극을 소개하지만 -10 °C·40 표시하지 않는다.
- 근거: TradeKorea 판매 페이지. https://www.tradekorea.com/product/detail/P315093/Cryocell-(Professional-No-Needle-Mesotherapy).html · SJ Global 공식 페이지. http://sjglobal.net/ko/portfolio/cryocell/
- 고칠 방향: 제조사 IFU·사양서로 교체하는 것이 우선이다. 구하지 못하면 `판매사 자료`라는 조건을 계속 명시하고 확정 사양처럼 요약하지 않는다.

### W04 · WARN · R01 · 과거 허가 이력과 현재 기기 동일성이 확정되지 않음

- 위치: `book/11-other-energy/11-2-cryocell.md:47`.
- 무엇: 2010년 기사는 무허가 `크라이오원`과 같은 목적의 `크라이오셀`을 과거에 허가받아 제조한 경력이 있는 사람을 언급한다. 현재 명동점의 크라이오셀과 같은 모델·허가인지는 밝히지 않는다.
- 근거: `무허가 의료기기 제조·유통회사 형사처벌`(의협신문, 2010-09-07). https://doctorsnews.co.kr/news/articleView.html?idxno=65047
- 고칠 방향: `과거 같은 목적으로 허가받은 동명 기기가 언급된다`로 조건을 보존하고, 현재 기기의 허가 근거로는 쓰지 않는다.

### W05 · WARN · R02 · 초록만 확인한 출처

- 위치: `book/11-other-energy/11-1-platinum-ptt.md:111-112`, `book/11-other-energy/11-2-cryocell.md:97-101` 및 이 각주를 재사용한 `index.md`·`11-compare.md`.
- 무엇: `lee`, `pulumati`, `kerschan`, `murray`, `zenzie`, `nair`, `diaz` 7종은 서지·초록만 확인했다. 초록에 있는 문장·수치는 일치했다.
- 근거: PubMed PMID 38954141, 38850426, 9816398, 37661604, 10685086, 10327395, 37290539. 예: https://pubmed.ncbi.nlm.nih.gov/38954141/ · https://pubmed.ncbi.nlm.nih.gov/37661604/
- 고칠 방향: 전문을 얻으면 재대조한다. 전문을 얻지 못하면 SPEC D13-⑧에 따라 WARN을 유지한다.

## 기타 검수 결과

- R03 층·구조: PASS. ②의 첫 줄에 쓴 `피지샘`, `모낭`, `표피`, `진피`, `혈관`은 0-1 열두 이름 범위에 든다. 출처와도 일치했다.
- R04 단위·수치: PASS. 140 nm, 800 nm, 10~50 J/cm², 30 ms, 1450 nm, -10 °C, 40,000 Dalton, 69%, 5.15, 1.6, 4.2, 70%, 50%를 원 출처 표기와 대조했다. 명동점 `1 회`, `5 회`도 매핑과 일치했다.
- R05 빠진 금기·심각한 부작용: 현재 열린 허가사항·IFU가 없어 빠짐 여부를 확정할 수 없다. 두 항 모두 IFU 금기를 `확인 필요`로 남겼다. 다만 F01처럼 연구 제외 기준을 금기처럼 두면 안 된다.
- R06·R07 어투·개조식: PASS. 의문문, 2인칭, 권유, 금지 광고어, 비개조식 문단은 없다. 플래티넘PTT 출시 기사의 홍보성 문구를 본문에서 그대로 복제하지 않고 `회사가 설명한다`로 조건을 달았다.
- R08 그림: PASS. `img/REQUESTS.md:3-10`, `11-1-platinum-ptt.md:22-24`, `img/11-1-photothermal.svg` 사이의 층·모낭 방향·입자 방향·열 표시가 일치한다. 그림 글자는 모두 한국어이다.
- R10·R15 목차·항 나눔: PASS. 레이저 광열+백금 나노 입자와 냉각+이온 도입은 원리·설계가 달라 둘로 나눈 것이 타당하다. 원리상 9장·13-2와 가깝다는 사실과 코디 결정으로 11장에 둔다는 사실을 `index.md:10-11`과 각 항 ① 첫 줄에 명시했다.
- R12 비교표: 항 본문과는 일치한다. 다만 F01의 제외 기준 요약을 본문과 함께 고쳐야 한다.
- R13 범위: PASS. 가격·이벤트·baseline 제외 항목은 없다.
- R14 적응증 갈래: PASS. 허가사항을 확인하지 못한 두 항 모두 허가 적응증을 `확인 필요`로 남기고 판매사·제조사·연구의 쓰임을 `그 밖의 쓰임`에 두었다.
- R16 title·hub: PASS. baseline과 명동점 매핑 원문에 일치했다.

## 재검수 요청

- F01을 고친 뒤 `uv run scripts/check.py book/11-other-energy`를 다시 실행하고, 수정된 `11-1-platinum-ptt.md`·`11-compare.md`를 재검수한다.
- W01~W05는 장을 막지는 않지만 코디가 사용자에게 보여야 한다.
