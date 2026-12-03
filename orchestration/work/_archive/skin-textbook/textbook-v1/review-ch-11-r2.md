# 11 그 밖의 에너지 장 재검수 2회차

## 판정

- **PASS**
- 기계 검사: `uv run scripts/check.py book/11-other-energy` 종료 코드 0, 실패 0.
- 수동 재검수: FAIL 0건, WARN 2건.
- SPEC §10 2단계를 통과했다. WARN은 코디가 사용자에게 보여야 한다.

## 재검수 범위

- 이전 리포트 `review-ch-11.md`의 FAIL 1건·WARN 5건을 먼저 항목별로 재검수했다.
- `11-1-platinum-ptt.md`: 각주가 붙은 사실 줄 37/37개를 확인했다. 수정된 연구 대상·제외 기준은 Paithankar 전문과 재대조했다.
- `11-2-cryocell.md`: 각주가 붙은 사실 줄 29/29개를 확인했다. 수정된 제조사·과거 허가 이력 문구를 SJ Global 공식 페이지와 2010년 의협신문 기사로 재대조했다.
- `11-compare.md`: 2/2행을 수정된 항 본문과 대조했다.
- `index.md`·`img/REQUESTS.md`·`img/11-1-photothermal.svg`는 주변 회귀를 확인했다.

## 이전 지적 해소 판정

### F01 · PASS(해소) · R01/R05/R11 · 연구 제외 기준을 금기·병용 금지에서 제거함

- 위치: `book/11-other-energy/11-1-platinum-ptt.md:71`, `book/11-other-energy/11-1-platinum-ptt.md:89-103`, `book/11-other-energy/11-compare.md:9`.
- 확인: 여드름 전신약·경구 레티노이드·최근 12개월 IPL·레이저 치료를 금기와 병용 금지에서 제거했다. `⑥ 효과`에서 금 입자 임상시험의 `연구 제외 기준`으로 명시해 조건을 정확히 보존했다. `⑧ 같이 받으면 안 되는 시술`은 제조사 지침이 없다는 `확인 필요`로 남겼다.
- 근거: Paithankar DY et al., *J Invest Dermatol* 2015, PMC4580730, Methods의 inclusion criteria·“Key exclusion criteria”. https://pmc.ncbi.nlm.nih.gov/articles/PMC4580730/ · 전문 대조 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4580730/fullTextXML
- 남은 일: 없음.

### W01 · PASS(해소) · R01/R11 · 시점 없는 추적 설문을 `지속`에서 제거함

- 위치: `book/11-other-energy/11-2-cryocell.md:60-65`, `book/11-other-energy/11-compare.md:10`.
- 확인: 추적 시점이 없는 부종 70%·홍반 50% 설문 문장을 `지속`에서 제거했다. 본문과 비교표 모두 지속 시간을 `확인 필요`로 남겼다.
- 근거: Murray TN et al., *Lasers Surg Med* 2024, PMID 37661604 초록. https://pubmed.ncbi.nlm.nih.gov/37661604/
- 남은 일: 없음.

### W02 · PASS(해소) · R09 · 제조사를 공식 출처로 닫음

- 위치: `book/11-other-energy/11-2-cryocell.md:15-16`, `book/11-other-energy/11-2-cryocell.md:48`, `book/11-other-energy/11-2-cryocell.md:97`, `book/11-other-energy/11-compare.md:10`, `book/11-other-energy/11-compare.md:26`.
- 확인: SJ Global 공식 CRYOCELL 페이지를 각주로 추가하고 `제조사: 에스제이글로벌(SJ Global)`을 분리해 적었다. 공개 출처로 닫히지 않는 모델명·품목허가 번호·등급만 `확인 필요`로 남겼다.
- 근거: SJ Global 공식 `CRYOCELL` 제품 페이지. http://sjglobal.net/ko/portfolio/cryocell/
- 남은 일: 모델명·품목허가 번호·등급은 여전히 확인 필요이지만, 이는 새 FAIL이 아니다.

### W04 · PASS(해소) · R01 · 과거 허가 이력과 현재 기기를 분리함

- 위치: `book/11-other-energy/11-2-cryocell.md:50`.
- 확인: 기사가 언급한 것을 `과거에 같은 목적의 의료기기(크라이오셀)로 허가받아 제조한 경력이 있는 사람`으로 정확히 적었다. 명동점 기기와 같은 모델·허가인지는 기사가 밝히지 않는다는 조건도 추가했다.
- 근거: `무허가 의료기기 제조·유통회사 형사처벌`(의협신문, 2010-09-07). https://doctorsnews.co.kr/news/articleView.html?idxno=65047
- 남은 일: 없음.

## 남은 WARN

### W03 · WARN(유지) · R01/R02 · 크라이오셀 사양이 판매사 자료에 의존함

- 위치: `book/11-other-energy/11-2-cryocell.md:12-14`, `book/11-other-energy/11-2-cryocell.md:17`, `book/11-other-energy/11-2-cryocell.md:39`, `book/11-other-energy/11-2-cryocell.md:45-47`, `book/11-other-energy/11-2-cryocell.md:88`, `book/11-other-energy/11-compare.md:10`.
- 무엇: -10 °C, 40,000 Dalton, 핸드피스 2개, 이온 도입은 Grand Medix의 TradeKorea 판매 등록 페이지와 일치한다. 다만 페이지는 Grand Medix의 업종을 `Trading Company`로 표시하며, 제조사 IFU·공식 사양서가 아니다. 원고는 이전과 같이 모두 `판매사`·`판매사 자료`라는 조건을 붙였다.
- 근거: TradeKorea 판매 페이지. https://www.tradekorea.com/product/detail/P315093/Cryocell-(Professional-No-Needle-Mesotherapy).html · SJ Global 공식 페이지. http://sjglobal.net/ko/portfolio/cryocell/
- 고칠 방향: 제조사 IFU·사양서를 얻으면 교체한다. 현재는 판매사 조건을 명시했으므로 WARN으로 유지한다.

### W05 · WARN(유지) · R02 · 초록만 확인한 출처

- 위치: `book/11-other-energy/11-1-platinum-ptt.md:110-111`, `book/11-other-energy/11-2-cryocell.md:100-104` 및 이 각주를 재사용한 `index.md`·`11-compare.md`.
- 무엇: `lee`, `pulumati`, `kerschan`, `murray`, `zenzie`, `nair`, `diaz` 7종은 PubMed 서지·초록만 확인했다. 원고의 문장·수치는 해당 초록과 일치한다.
- 근거: PubMed PMID 38954141, 38850426, 9816398, 37661604, 10685086, 10327395, 37290539. 예: https://pubmed.ncbi.nlm.nih.gov/38954141/ · https://pubmed.ncbi.nlm.nih.gov/37661604/
- 고칠 방향: 전문을 얻으면 재대조한다. 전문을 얻지 못하면 SPEC D13-⑧에 따라 WARN을 유지한다.

## 주변 회귀 검사

- R03·R04 층·수치: PASS. 수정 주변에 새 층 이름이나 수치 오류가 없다.
- R05 금기·심각한 부작용: PASS. 열린 IFU·허가사항이 없어 두 항 모두 해당 부분을 `확인 필요`로 남겼다. 임상시험 제외 기준을 금기로 쓰던 오류는 해소됐다.
- R06·R07 어투·개조식: PASS. 의문문, 2인칭, 권유, 금지 광고어, 비개조식 문단은 없다.
- R08 그림: PASS. 요청서·본문·SVG의 표피·진피·모낭·피지샘, 입자·레이저·열 방향이 여전히 일치하고 그림 글자는 모두 한국어이다.
- R10·R15 목차·항 나눔: PASS. 수정으로 원리·설계 기준이 바뀌지 않았다.
- R12 비교표: PASS. 이전 F01·W01·W02와 관련된 세 칸을 모두 항 본문과 같이 고쳤고, 현재 2/2행이 본문과 일치한다.
- R13·R14·R16 범위·적응증·title·hub: PASS. 수정 주변에 새 회귀가 없다.

## 미결·주의점

- W03·W05는 장을 막지 않는다. 코디가 WARN 목록으로 사용자에게 보이면 장은 진행할 수 있다.
- 저장소 검수 대상 파일은 수정하지 않았고, 이 리포트 1개만 생성했다.
