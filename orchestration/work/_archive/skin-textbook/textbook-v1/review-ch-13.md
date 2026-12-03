# 13-delivery 장 검수

- 검수일: 2026-12-03
- 전체 판정: **FAIL**
- 기계 검사: `uv run scripts/check.py book/13-delivery` **실패 0, 종료 코드 0**
- 검수 범위: `index.md`, 항 파일 7개, 비교표 2개, `img/REQUESTS.md`, SVG 2개
- 출처 대조: 검토 가능한 내용 줄 303개 가운데 원리·층·수치·효과·부작용·금기·단정 문장을 우선해 **118/303개**를 실제 출처와 대조했다. 파일별로는 `13-1-1` 18/48, `13-1-2` 12/35, `13-1-compare` 3/3, `13-2-1` 17/48, `13-2-2` 18/48, `13-2-3` 22/48, `13-2-4` 5/27, `13-2-compare` 5/5, `13-3-1` 18/41이다.

## 핵심 지적

### F01. `book/13-delivery/13-2-2-ldm-ulkin.md:12-17,47-53` · `book/13-delivery/13-2-compare.md:10` · **FAIL** · R01, R12

- 무엇: 명동점 KOS의 기기명은 `울킨`인데, 본문과 비교표는 독일 Wellcomet의 `LDM MED`/`LDM Triple`의 원리·주파수·깊이·효과를 `LDM 울킨`의 내용으로 사실상 제시한다. 항 본문 17줄은 두 기기가 같은지 확인하지 못했다고 스스로 밝힌다. 비교표는 이 핵심 불확실성을 빼고 `LDM 울킨`과 Wellcomet 제품을 같은 대상처럼 요약했다.
- 근거: Wellcomet 제조사 문서는 LDM MED와 LDM Triple을 설명할 뿐 `울킨`이나 명동점 기기와의 동일성을 입증하지 않는다: [LDM MED](https://www.wellcomet.de/html/page.php?page_id=32), [LDM Triple](https://www.wellcomet.de/html/page.php?page_id=33). KOS 스냅샷은 시술 `LDM`, 기기 `울킨`, 허브 제품 `PRD-687 울킨`만 주고 제조사·모델을 주지 않는다: `myeongdong-mapping-20261120-v3.json` (`26-LDM-ULKN-6MINUTE`, `26-LDM-ULKN-12MINUTE`).
- 고칠 방향: 울킨 본체·라벨·사용설명서로 제조사와 모델을 확정한 뒤 해당 모델의 원리만 남긴다. 확정 전에는 항·비교표·그림을 `Wellcomet LDM의 일반 자료로서 참고` 수준으로 명확히 낮추고 울킨에 적용하지 않는다.

### F02. `book/13-delivery/13-2-3-ionto.md:45-46` · **WARN** · R01, R04

- 무엇: 45줄은 일반적 최대 전류 밀도를 `0.5 mA/cm²`로 적지만, 46줄은 `cm²당 약 1 mA 이하`를 편안함을 위한 제한처럼 이어 적어 두 기준이 충돌하는 것처럼 보인다. 더 큰 문제는 `1 cm²에 1 mA`를 쓴 원문의 **3분 초과 금지** 조건이 빠졌다는 점이다.
- 근거: Rawat 등은 1 cm²에서 1 mA를 편안함 때문에 한계로 두면서 국소 자극·화상 때문에 3분을 넘기지 말라고 한다. 또 0.4–0.5 mA/cm²에서 수초 만에 혈관 반응이 시작될 수 있다고 적었다: [Transdermal Delivery by Iontophoresis](https://pmc.ncbi.nlm.nih.gov/articles/PMC2852061/), `Current strength` 단락.
- 고칠 방향: 46줄을 `1 cm²에 1 mA를 쓰는 경우 3분을 넘기지 않는다`로 조건까지 적고, 0.5 mA/cm² 통상 상한과 서로 다른 출처·조건임을 분리한다.

### F03. `book/13-delivery/13-2-3-ionto.md:61,64` · **WARN** · R01, R11

- 무엇: `평균 26개월 추적 관찰`은 효과가 26개월 지속됐다는 뜻이 아니다. 연구는 초기 집중 시술 뒤 유지 요법을 계속했고 추적 기간은 1–54개월이었다. `지속`에 배치하면 지속 효과로 읽히기 쉽다.
- 근거: [Taylor et al., PubMed PMID 23377327](https://pubmed.ncbi.nlm.nih.gov/23377327/) 초록은 병원 1회 뒤 1–2개월 동안 12–24회 자가 시술과 엄격한 유지 관리를 명시한다.
- 고칠 방향: 61줄을 `단독 1회의 지속 기간을 입증한 자료가 아님`으로 명시하거나 반복 주기 아래로 옮긴다.

### F04. `book/13-delivery/13-2-1-sonocare.md:14-19` · `book/13-delivery/index.md:12,18,26-28` · **WARN** · R01, R10

- 무엇: 소노케어 제조사가 공개한 사용목적은 통증 완화용 `초음파 자극기`이다. 소노포레시스 일반 원리는 논문으로 맞지만, 명동점의 소노케어가 약물 도입에 쓰이는지는 확인되지 않았다. 본문 19줄과 index 18줄이 이 문제를 올바르게 알리고 있어 즉시 사실 오류로는 보지 않지만, 절 배치는 코디 판단이 필요하다.
- 근거: [소노케어 제조사 누리집](https://sonocare.co.kr/) 사용목적; [Marathe et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11208788/) 소노포레시스 일반 원리.
- 고칠 방향: 실제 사용 제제·프로토콜·설정을 확인하거나, 확인 전에는 제품 원리와 소노포레시스 일반 원리를 분리해 적는다.

### F05. `book/13-delivery/13-2-4-ionzyme.md:12-14,33` · **WARN** · R09, R10

- 무엇: `이온자임`은 서로 다른 공개 제품명·관리명으로 쓰이고 있다. 이때문에 명동점 기기를 공개 자료만으로 특정할 수는 없지만, `제조사 자료에서 찾지 못했다`는 확인 필요를 더 정밀하게 닫을 공개 후보는 있다.
- 근거: [Environ IONZYME DFII 설명서](https://www.careconcept.biz/media/4a/1b/5d/1742568616/environDFmaschine.pdf?ts=1742568616#page=3)는 22 kHz 소노포레시스와 최대 20 mA 이온토포레시스를 결합한 별도 제품을 설명한다. 반면 국내 중고 의료기기 등록에는 `(주)퀀텍 이온자임`도 있다: [메디포르테 등록](https://www.mediforte.co.kr/product/list/2026020486953132). 두 자료 모두 명동점 기기의 동일성은 입증하지 못한다.
- 고칠 방향: 후보 모델을 지어내지 말고, 기기 사진·라벨·사용설명서로 Environ DF, 퀀텍 제품 등을 순서대로 배제·확정한다. 원리가 확정되기 전까지는 13-2 배치를 코디 판단으로 남긴다.

### F06. `book/13-delivery/index.md:17` · **WARN** · R09

- 무엇: `13-1 주입기 · 분사기`로 넓혀야 한다는 항목은 이미 baseline 목차에 반영되어 있다. 그런데도 `목차 확인 필요` 표시로 남아 있다.
- 근거: `baseline-toc.md` §2의 13장 행은 `13-1 주입기 · 분사기`로 확정되어 있다.
- 고칠 방향: 17줄의 `확인 필요`를 닫고 절 이름을 넓힌 이유만 평서문으로 남긴다.

### F07. 여러 파일의 `(초록만 확인)` 각주 · **WARN** · R02

- 위치: `13-1-1-dermashine.md:108-110`, `13-2-2-ldm-ulkin.md:108`, `13-2-3-ionto.md:103-106`, `13-3-1-o2toderm.md:97-98`, 그리고 같은 출처를 반복한 비교표 각주.
- 무엇: SPEC R02가 정한 대로 초록만 확인한 각주는 모두 WARN이다. 본 검수에서 PubMed 초록을 열어 대조했고, 표시가 빠진 초록 전용 인용은 찾지 못했다.
- 근거: [Choi 2020](https://pubmed.ncbi.nlm.nih.gov/32621657/), [Seok 2016](https://pubmed.ncbi.nlm.nih.gov/27401775/), [Ahn 2024](https://pubmed.ncbi.nlm.nih.gov/37877460/), [Huh 2003](https://pubmed.ncbi.nlm.nih.gov/12771472/), [Taylor 2013](https://pubmed.ncbi.nlm.nih.gov/23377327/), [Yan 2022](https://pubmed.ncbi.nlm.nih.gov/35094483/), [Kurokawa 2017](https://pubmed.ncbi.nlm.nih.gov/27743393/), [Stücker 2002](https://pubmed.ncbi.nlm.nih.gov/11826181/), [Parnis 2024](https://pubmed.ncbi.nlm.nih.gov/38356446/).
- 고칠 방향: 원문을 구할 수 있는 논문은 원문으로 재검증하고, 그렇지 못한 경우 현재 표시를 유지한다.

## 항목별 통과 결과

- **R03 층·깊이: PASS.** 본문의 층 이름은 0-1 용어 범위를 지켰고, Wellcomet의 1/3/10/19 MHz 반가층 깊이와 스토케르 논문의 0.25–0.40 mm 수치는 출처와 맞았다. 단 F01처럼 Wellcomet 수치를 울킨에 적용할 수 있는지는 별개의 제품 동일성 문제다.
- **R05 금기·중대 부작용: PASS(열린 IFU 범위).** Richmar Ionto+ IFU의 심장박동기·전류 반응·약물 과민·손상 피부·가슴 횡단·머리 횡단·눈 주위 경고는 `13-2-3:81-83`에 반영됐다. 더마샤인·라라젯·소노케어·LDM·이온자임·오투덤의 제품 IFU는 공개 자료로 열지 못했고 본문이 각각 확인 필요로 표시했다.
- **R06·R07 문체·개조식: PASS.** 본문 의문문 0개, 서술형 문단 0개이며 평서·개조식을 지켰다. 제조사 효과 문구는 `제조사는 … 설명한다`로 구분했다.
- **R08 그림: PASS.** `img/REQUESTS.md:3-19`의 두 요청과 SVG 두 개의 글자·층·화살표를 대조했다. `13-2-3-iontophoresis.svg`는 양극 → 음극 전기 삼투와 양전하 이온의 하향 전기 이동을, `13-2-2-frequency-depth.svg`는 19/10/3/1 MHz에 1.5 mm/3 mm/1 cm/3 cm와 끊긴 축을 표시했다. 그림 속 글자는 한국어이고 본문·근거와 맞았다.
- **R12 비교표: F01 외 PASS.** 더마샤인/라라젯·소노케어·이온토·이온자임 요약은 항 본문의 수치·주기·금기와 일치했다.
- **R13·R14 범위·적응증 갈래: PASS.** 가격·이벤트는 없고, 허가와 연구·제조사 쓰임을 구분했다.
- **R15 항 나눔: PASS.** 더마샤인과 라라젯, 소노케어와 LDM, 이온토와 이온자임을 설계·식별 상태별로 따로 둔 구성은 합리적이다. 단 이온자임 원리가 확정되면 다시 본다.
- **R16 title·hub: PASS.** 현재 제공된 KOS v3 스냅샷의 배정 진료항목 합집합과 각 파일의 `title`/`hub`를 대조했다. 예를 들어 LDM·소노케어·오투덤 택1 항목은 `PRC-547, PRC-541` 및 제품 3개를, 이온토는 `PRC-549`를 주고 파일과 일치했다.

## 열어 확인한 주요 근거

- 제조사: Huons Meditech Dermashine Balance/Pro/Duo RF/주사침, H2MEDI Lalajet/Triple Jet, Newpong Sonocare, Wellcomet LDM MED/Triple, O2toDerm 제품 목록.
- 원문·전문 문서: Marathe 2024 소노포레시스 전문, Rawat 2008 이온토포레시스 전문, LDM 여드름·셀룰라이트 연구 전문, Richmar Ionto+ IFU, 식약처 의료기기 품목·등급 규정 A16110.01.
- 초록: Choi, Seok, Ahn, Huh, Taylor, Yan, Kurokawa, Stücker, Parnis 등의 PubMed 초록. 초록 범위를 넘어서 대조하지 않았다.
- 열지 못한 것: 제품별 공개 IFU가 없는 더마샤인·라라젯·소노케어·LDM·이온자임·오투덤의 사용설명서. 이 부분은 본문의 확인 필요와 같이 미결이다.

## 결론

F01의 제품 동일성·비교표 출처 불일치가 있어 SPEC §9에 따라 장 판정은 **FAIL**이다. F01을 고친 뒤 F02–F07을 같이 반영하고 `check.py` 부터 다시 검수해야 한다.
