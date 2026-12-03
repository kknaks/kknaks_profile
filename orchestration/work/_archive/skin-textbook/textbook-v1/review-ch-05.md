# 05-lipolysis 장 검수 보고서

- 검수일: 2026-12-03
- 대상: `book/05-lipolysis/` 전체
- 종합 판정: **FAIL**
- 기계 검사: `uv run scripts/check.py book/05-lipolysis` **PASS (0 실패)**

## 검수 범위와 출처 접근

- 항 본문의 내용 줄 120/120줄을 읽었다. 각주가 붙은 내용 줄은 105줄이며, 이 중 97줄은 연결된 공개 원문·허가사항에서 직접 대조했다.
- 직접 대조하지 못한 8줄은 다음과 같다. 7줄은 각주가 지시하는 `clinic_chat/data/kos/myeongdong-mapping-20261120-v3.json`을 현재 워크트리와 접근 가능한 작업 디렉터리에서 찾을 수 없었고, 1줄은 검색 조건이 보존되지 않은 식약처 일반 검색 페이지라 결과를 재현할 수 없었다.
- 열어 대조한 핵심 원문은 식약처 벨라콜린주 허가사항, DailyMed KYBELLA 2026-09 라벨, 동국제약 밀리핏주 제품·출시 자료, NECA 「자가 혈소판 풍부 혈장 치료술 및 저삼투압 지방용해술」 보고서, Park 등 2024 전문, Seo 등 2024 전문, KR20220076382A 특허, Dayan 등 PubMed 초록이다.

## FAIL

### F01. 성분을 모르는 혼합물에 데옥시콜산 금기를 확정 적용함

- 위치: `book/05-lipolysis/5-2-cerafit.md:49`, `book/05-lipolysis/5-2-cerafit.md:84`
- 규칙: R01 내용-출처 일치, R11 항 내부 모순
- 무엇: 49줄은 세라핏에 데옥시콜산이 들어가는지 공개 출처로 확인되지 않았다고 적었지만, 84줄은 세라핏의 금기처럼 “데옥시콜산 제제”의 복부 성형술 후 지방괴사·감염 위험을 단정한다. 같은 항 안에서 성분 미확인과 성분 특이 위험이 충돌한다.
- 근거: 식약처 벨라콜린주 허가사항은 데옥시콜산 주사의 허가 범위와 경고를 턱밑 지방으로 한정한다. NECA 보고서는 저삼투압 지방용해술을 별도 혼합술로 다루며 세라핏의 실제 조성을 제시하지 않는다. [식약처 벨라콜린주](https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=202400198), [NECA 보고서 PDF](https://neca.scholarworks.kr/api/assets/a83c5d8b-cc79-47fe-ad06-07956cf1384e/download)
- 고칠 방향: 세라핏 실제 혼합 성분에서 데옥시콜산을 확인하기 전에는 84줄을 세라핏 금기로 두지 않는다. 데옥시콜산이 실제 포함되는 별도 프로토콜을 설명하려면 제품·혼합비 근거를 붙이고 조건부 문장으로 분리한다.

### F02. 재현할 수 없는 일반 검색 링크로 “허가 적응증 없음”을 단정함

- 위치: `book/05-lipolysis/5-2-cerafit.md:33`, `book/05-lipolysis/5-compare.md:10`
- 규칙: R01 내용-출처 일치, R02 출처 접근성
- 무엇: 각주 URL은 검색어와 결과가 보존되지 않은 식약처 의약품 일반 검색 첫 화면이다. 이 링크에서는 “세라핏”, “하프셀라인” 검색 결과 0건을 재현할 수 없으며, 검색 결과 0건만으로 특정 혼합술의 “허가 효능·효과 없음”까지 확정할 수도 없다.
- 근거: 각주가 가리키는 [식약처 의약품 검색](https://nedrug.mfds.go.kr/searchDrug)은 쿼리가 없는 일반 페이지다. 반면 개별 허가 제품은 품목 상세 페이지에서 효능·효과가 명시된다([벨라콜린주 예시](https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=202400198)).
- 고칠 방향: 검색어·검색일·결과가 재현되는 식약처 출력물 또는 개별 품목 허가사항을 근거로 바꾼다. 확보 전에는 “공개 허가 품목을 확인하지 못함”으로 낮추고 `〔확인 필요〕`로 둔다. 비교표도 같은 수준으로 맞춘다.

### F03. 핵심 원장 파일 부재로 병원 취급 항목·단위·허브 연결을 검증할 수 없음

- 위치: `book/05-lipolysis/5-1-deoxycholic-acid.md:6`, `book/05-lipolysis/5-1-deoxycholic-acid.md:68`, `book/05-lipolysis/5-1-deoxycholic-acid.md:70`, `book/05-lipolysis/5-2-cerafit.md:6`, `book/05-lipolysis/5-2-cerafit.md:12`, `book/05-lipolysis/5-2-cerafit.md:37`, `book/05-lipolysis/5-2-cerafit.md:48`, `book/05-lipolysis/5-2-cerafit.md:55`, `book/05-lipolysis/5-2-cerafit.md:57`, `book/05-lipolysis/index.md:20`, `book/05-lipolysis/index.md:28`
- 규칙: R02 출처 접근성, R04 원장 정합, R16 허브 연결
- 무엇: 각주와 front matter가 의존하는 `clinic_chat/data/kos/myeongdong-mapping-20261120-v3.json`이 현재 워크트리 및 접근 가능한 작업 디렉터리에 없다. 따라서 “밀리핏(기타)”, “세라핏주”, 용량 단위, 분류, `stem_cell`/`beauty` 허브 값과 제목 연결을 원장과 대조할 수 없다. 7개 원장 의존 내용 줄은 직접 검증 집계에서 제외했다.
- 근거: `_RESUME.md`의 결정과 SPEC R04·R16은 KOS 원장을 직접 열어 항 이름·허브·단위를 확인하도록 요구한다. 해당 상대 경로 파일은 존재하지 않았다.
- 고칠 방향: 원장 JSON을 검수 가능한 경로에 제공한 뒤 항 이름·용량 단위·허브 제목을 다시 대조한다. 원장이 확보될 때까지 병원 취급 사실과 단위를 공개 출처로 대체 검증할 수 없으므로 완료 판정을 내리지 않는다.

## WARN

### W01. 단일 증례의 조건부 결론을 모든 복부 피판 재건으로 넓힘

- 위치: `book/05-lipolysis/5-2-cerafit.md:94`, `book/05-lipolysis/5-compare.md:10`
- 규칙: R01 내용-출처 일치
- 무엇: 본문은 복부 지방분해주사 이력이 있으면 유방 재건 전 CT 혈관조영과 수술 중 ICG 평가를 고려한다고 일반화한다. 원문은 1명 증례이며, 특히 광범위한 피부 피판을 보존하는 skin-sparing mastectomy에서 이 평가를 강조하고 nipple-sparing/minimal-skin 상황은 영향이 제한적일 수 있다고 구분한다.
- 근거: Seo et al., 2024, 단일 증례 전문. [PMC 전문](https://pmc.ncbi.nlm.nih.gov/articles/PMC11002493/), [PubMed](https://pubmed.ncbi.nlm.nih.gov/38601296/)
- 고칠 방향: “단일 증례에서, 특히 광범위 피부 피판을 보존하는 재건에서는 고려가 제안되었다”처럼 근거 수준과 적용 조건을 함께 적는다. 비교표도 같은 조건을 유지한다.

### W02. 초록만 확인한 출처를 핵심 문장에 사용함

- 위치: `book/05-lipolysis/5-1-deoxycholic-acid.md:16`, `book/05-lipolysis/5-1-deoxycholic-acid.md:78`, `book/05-lipolysis/5-2-cerafit.md:79`, `book/05-lipolysis/5-2-cerafit.md:94`, `book/05-lipolysis/5-compare.md:9`, `book/05-lipolysis/5-compare.md:10`
- 규칙: R02 출처 접근성의 의무 WARN
- 무엇: 출처 정의에 `(초록만 확인)`이 남아 있다. Dayan의 4년 지속성은 PubMed 초록에서 확인되지만 전문 대조가 아니며, Rotunda PMID 16310057 페이지는 검수 시 초록 자체가 표시되지 않았다. Seo 논문은 현재 PMC 전문이 공개되어 있어 초록 한정 표시를 유지할 이유가 없다.
- 근거: [Dayan PubMed](https://pubmed.ncbi.nlm.nih.gov/27787266/), [Rotunda PubMed](https://pubmed.ncbi.nlm.nih.gov/16310057/), [Seo PMC 전문](https://pmc.ncbi.nlm.nih.gov/articles/PMC11002493/)
- 고칠 방향: 전문이 공개된 Seo는 전문을 대조해 출처 표시를 갱신한다. Dayan·Rotunda는 전문 확보 전 근거 수준을 유지해서 표시하고, 초록 범위를 넘는 단정은 피한다.

### W03. 임상 지방종 논문이 “시험관·조직 시험” 설명의 직접 근거가 아님

- 위치: `book/05-lipolysis/5-1-deoxycholic-acid.md:16`
- 규칙: R01 내용-출처 일치, R02 출처 접근성
- 무엇: 인용된 Rotunda et al. PMID 16310057은 포스파티딜콜린/데옥시콜산 주사로 지방종을 치료한 임상 논문이다. 문장의 “시험관과 조직 시험”에서 두 성분을 비교했다는 설명을 직접 확인할 수 있는 출처가 아니다.
- 근거: [Rotunda et al., 2005 PubMed](https://pubmed.ncbi.nlm.nih.gov/16310057/). 직접적인 세포막 detergent 효과는 별도 연구인 Rotunda et al., 2004, *Detergent effects of sodium deoxycholate are a major feature of an injectable phosphatidylcholine formulation used for localized fat dissolution*, DOI `10.1111/j.1524-4725.2004.30305.x`가 더 적합하다.
- 고칠 방향: 시험관·조직 비교를 직접 수행한 원저로 각주를 교체하고, 현재 임상 논문은 임상 관찰을 설명하는 문장에만 사용한다.

### W04. 밀리핏의 벤질알코올 문구와 첨가제 목록이 충돌하는데 공통 금기 사유처럼 읽힘

- 위치: `book/05-lipolysis/5-1-deoxycholic-acid.md:56`, `book/05-lipolysis/5-1-deoxycholic-acid.md:57`, `book/05-lipolysis/5-1-deoxycholic-acid.md:113`
- 규칙: R01 내용-출처 일치, R05 금기·부작용, R11 항 내부 일관성
- 무엇: 본문은 56~57줄에서 밀리핏 공식 첨가제 목록에 벤질알코올이 없는데 허가 문구에는 “벤질알코올 함유” 금기가 있다고 정확히 문제를 표시한다. 그러나 113줄은 두 제품 모두가 실제로 벤질알코올을 함유하는 것처럼 괄호 사유를 통합해 적어 독자가 확인된 성분으로 받아들일 수 있다.
- 근거: [동국제약 밀리핏주 제품 정보](https://www.dkpharm.co.kr/product/view.php?idx=306)는 첨가제로 벤제토늄염화물 등을 제시하고 벤질알코올을 열거하지 않는다. [식약처 벨라콜린주](https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=202400198)는 벤질알코올을 첨가제로 명시한다.
- 고칠 방향: 금기 자체는 두 허가사항에 기재된 대로 보존하되, 벨라콜린은 성분 확인, 밀리핏은 허가문구-첨가제 목록 불일치로 제품별 분리 표기한다.

## PASS 및 정합 확인

- R03 층·해부: `5-1`은 진피, 피하지방, 넓은목근, 혈관, 신경, 침샘을 구분하고 주입층과 피해야 할 층을 허가사항과 맞게 설명한다.
- R05 금기·부작용: `5-1`은 감염, 과민, 하악변연신경, 연하곤란, 혈관·신경·침샘 회피와 허가사항의 주요 이상반응을 빠뜨리지 않았다. 다만 W04처럼 제품별 첨가제 충돌 표시는 보강해야 한다.
- R06·R07 문체: 의문문·광고성 표현 없이 교과서 평서와 개조식을 유지했다. 기계 검사도 0 실패다.
- R08 그림: `img/REQUESTS.md`의 2개 요청은 각각 `5-1`의 중간 피하층 수직 주입·1cm 간격·0.2mL와 `5-2`의 저삼투압 지방용해술 원리를 본문 및 출처와 맞게 요청한다. 요청되지 않은 그림은 없다.
- R09 확인 필요: 세라핏 조성·깊이·효과·금기는 공개 자료와 특허만으로 닫을 수 없다. 특허 KR20220076382A는 하프셀라인 및 효소 범위를 설명하지만 “세라핏” 제품명과 실제 처방을 확인하지 않는다. 공개 출처로 닫을 수 있었던 `〔확인 필요〕`는 발견하지 못했다.
- R10 수치: 벨라콜린의 10mg/mL, 0.2mL, 1cm, 2mg/cm², 최대 50회·10mL, 1개월 이상 간격·최대 6회와 이상반응 수치는 식약처 허가사항 및 DailyMed와 일치한다.
- R12 비교표: F02와 W01을 제외한 원리·부위·효과·한계·부작용은 각 항 본문과 일치한다.
- R15 항 나눔: 밀리핏과 벨라콜린은 동일 유효성분·농도·적응증·용법을 공유하고 첨가제 차이를 본문에서 구분하므로 한 항으로 묶는 것이 타당하다. 세라핏/저삼투압 지방용해술은 조성과 원리가 달라 별도 항으로 둔 것도 타당하다.

## 결론

기계 형식과 공개 허가 제품인 데옥시콜산 항의 수치·주입층은 대체로 정확하다. 그러나 세라핏 항에는 성분 미확인 상태에서 데옥시콜산 특이 금기를 적용한 내부 모순이 있고, “허가 적응증 없음”의 근거 링크가 재현되지 않으며, KOS 원장 부재로 병원 항목·단위·허브를 확인할 수 없다. F01~F03을 해소하고 W01~W04를 보정한 뒤 재검수가 필요하다.
