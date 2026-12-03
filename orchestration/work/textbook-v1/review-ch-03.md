# 03-biostimulator 검수 보고서

- 검수일: 2026-12-03
- 대상: `book/03-biostimulator/` 전체
- 기준: SPEC-001 §9 R01~R09 · §10, `_RESUME.md` §2, `baseline-toc.md` §2 · §4
- 최종 판정: **FAIL**
- 기계 검사: `uv run scripts/check.py book/03-biostimulator` 1회 실행, 종료 코드 0, 실패 0건

## 1. 출처 대조 범위

- 내용 줄 산정: front matter · 제목 · 빈 줄 · 각주 정의 · 구조 줄을 빼고 사실을 담은 목록 및 표 행을 셌다.
- `3-1-1-sculptra.md`: 우선순위 칸 37줄 / 전체 61줄 대조.
- `3-1-2-olidia.md`: 우선순위 칸 29줄 / 전체 53줄 대조.
- `3-2-1-juvelook.md`: 우선순위 칸 31줄 / 전체 55줄 대조.
- `3-3-1-radiesse.md`: 우선순위 칸 41줄 / 전체 71줄 대조.
- `index.md`와 `3-1-compare.md`: 사실 · 배정 행 26줄 / 26줄 대조.
- 합계: 164줄 / 266줄을 직접 대조했다. 항 파일은 브리프가 정한 우선순위인 ① 원리 · ② 닿는 층 · ⑤ 단위 · ⑥ 효과 · ⑦ 부작용 · 금기 및 단정 문장을 먼저 봤다.
- 실제로 연 주요 원문: Sculptra AU IFU, Sculptra FDA P030050/S039 라벨 · 환자 안내, OLIDIA PRP-IFU-001, 식약처 의료기기안심책방 공개 검색 결과, Juvelook Volume 비교 임상 및 물성 논문 전문, RADIESSE (+) IFU, FDA PMA P050052 자료, CaHA 합의문 · 기전 논문 전문이다.
- PubMed PMID만 적고 `(초록만 확인)`으로 표시한 출처는 초록까지만 대조했다. 해당 줄은 아래 R02 WARN에 따로 적었다.

## 2. FAIL — 수정 뒤 재검수 필요

### F01. 장 개요가 모든 제품에 즉시 효과가 없다고 일반화한다

- 판정: **FAIL — R01 출처 불일치 · 조건 빠짐**
- 위치: `book/03-biostimulator/index.md:14`
- 무엇: “효과는 주입 직후가 아니라 몇 주에 걸쳐 서서히 나타난다”는 장 전체 단정이다. 같은 장의 래디어스 본문은 CMC 겔 운반체가 주입 직후 부피를 채운다고 적고(`3-3-1-radiesse.md:13,76`), Juvelook 인용 논문도 비가교 HA의 즉시 수분 공급 · 부풀림을 적는다(`3-2-1-juvelook.md:16`). 각주 `sptg`와 `jmfds`만으로 CaHA까지 포괄할 수도 없다.
- 근거: RADIESSE (+) IFU · Merz · https://radiesse.com/app/uploads/2024/04/instructions-for-use-radiesse-plus-lidocaine.pdf ; Park JY et al. · https://pmc.ncbi.nlm.nih.gov/articles/PMC12802405/
- 고칠 방향: 제품별로 “조직 재형성 효과는 수주에 걸쳐 나타난다”와 “운반체 · HA · 겔에 따른 즉시 부피 변화가 있을 수 있다”를 분리하고, 장 전체를 포괄하는 각주를 단다.

### F02. 스컬트라 IFU의 중요한 대상자 경고가 빠졌다

- 판정: **FAIL — R05 빠진 중요 경고**
- 위치: `book/03-biostimulator/3-1-1-sculptra.md:86-94`
- 무엇: 이 항이 실제로 인용한 2026년 호주 IFU에는 18세 미만 사용 금지, 임신 · 수유 중 안전성 미확립, 출혈 장애 · 항응고제/혈소판 기능 영향 물질 사용 시 주의, 자가면역질환 · 면역억제 치료 중 주의가 있다. ⑦에는 이 네 묶음이 없다.
- 근거: Sculptra Instructions for Use AU August 2026, `Patient target group`, `Warnings`, `Precautions` · Galderma · https://www.galderma.com/sites/default/files/2026-09/Sculptra%20IFU_AU_August%202026.pdf
- 고칠 방향: 엄밀한 금기와 “안전성 미확립/주의”를 구분해 ⑦에 넣는다. 임신 · 수유 · 연령은 금기처럼 단정하지 말고 IFU 문언 그대로 쓴다.

### F03. 래디어스와 래디어스(+)를 한 제품처럼 섞어 제품 정체성과 금기를 흐린다

- 판정: **FAIL — R01 · R05 · D4 제품 단위 위반**
- 위치: `book/03-biostimulator/3-3-1-radiesse.md:3,44,61-62,101-103,126`
- 무엇: 제목과 명동점 배정은 일반 `래디어스`인데, 성분 · 금기 · 대부분의 안전성 근거는 0.3% 리도카인이 든 미국 `RADIESSE (+)` IFU다. 국내 공개 기록에는 리도카인 없는 `RADIESSE Injectable Implant 1.5mL`(수허10-1238호)와 `RADIESSE + Lidocaine Injectable Implant 1.5mL`(수허17-91호)가 별도 허가로 존재한다. 현재 KOS의 “래디어스”만으로 어느 제품인지 확정되지 않아 리도카인 성분과 아미드계 국소마취제 과민 금기를 명동점 제품 사실처럼 읽게 한다.
- 근거: 식약처 의료기기안심책방 Radiesse 검색 결과 · https://emedi.mfds.go.kr/search/data/list?chkGroup=GROUP_BY_FIELD_01&chkList=1&pageNum=1&query2=Radiesse&searchYn=true&tabGubun=1 ; 국내 RADIESSE IFU · Merz · https://www.ifu.merzaesthetics.com/products/download/53891/RADIESSE%C2%AE-1.5-KR-V02-01-APR-2025.pdf ; 국내 RADIESSE + Lidocaine IFU · Merz · https://www.ifu.merzaesthetics.com/products/download/53895/RADIESSE%C2%AE-%28%2B%29%20Lidocaine-KR-V02-01-APR-2025.pdf
- 고칠 방향: 명동점 사용 모델을 확인한다. 미확인이면 ④ 첫 줄에 제품 식별을 `〔확인 필요〕`로 두고, 일반형과 (+)형을 라인업 표로 분리해 성분 · 허가번호 · 리도카인 관련 금기를 각각 적는다.

### F04. ⑧에 시술이 아닌 사후관리 · 합병증 치료 · “상호작용 미연구”를 넣었다

- 판정: **FAIL — SPEC §4 ⑧ 및 R07 칸 불일치**
- 위치: `book/03-biostimulator/3-1-1-sculptra.md:100-108`, `book/03-biostimulator/3-1-2-olidia.md:94-102`, `book/03-biostimulator/3-2-1-juvelook.md:96-105`, `book/03-biostimulator/3-1-compare.md:9-10`
- 무엇: 스컬트라 · 올리디아의 “마사지”는 다른 시술이 아니라 사후관리다. 올리디아의 “다른 약 · 성분 · 이식물과의 상호작용: 연구되지 않았다”는 같이 받는 시술의 근거가 아니다. 쥬베룩의 단극성 고주파 줄은 눈 밑 결절을 치료한 증례이지 쥬베룩과 같이 받는 시술 근거가 아니다. 비교표도 올리디아의 상호작용 미연구를 ⑧ 요약으로 되풀이한다.
- 근거: SPEC-001 §4 ⑧ “`- <시술 이름>: <이유>`”, OLIDIA IFU의 aftercare 및 Interaction 절 · https://dermatic.pl/media/catalog/product/o/l/olidia_ifu.pdf ; Seo SB et al. J Cosmet Dermatol 2025;24:e16575 · PMID 39283001(초록만 확인)
- 고칠 방향: 마사지는 별도 사후관리 줄 또는 ⑦ 주의사항으로 옮긴다. 합병증 치료 증례는 ⑦로 옮긴다. ⑧에는 실제 병행 시술과 병행/회피 이유를 직접 다룬 근거만 남기고 비교표도 함께 맞춘다.

## 3. WARN — 장 진행 전 확인 권고

### W01. 공개 자료로 닫을 수 있는 `〔확인 필요〕`가 남았다

- 판정: **WARN — R09**
- 위치: `book/03-biostimulator/3-1-2-olidia.md:39`
- 무엇: 식약처 공개 검색에서 올리디아 · 올리디아 120은 제허21-599호, 4등급, 조직수복용재료로 열린다.
- 근거: 식약처 의료기기안심책방 올리디아 검색 결과 · https://emedi.mfds.go.kr/search/data/list?chkGroup=GROUP_BY_FIELD_01&chkList=1&pageNum=1&query2=%EC%98%AC%EB%A6%AC%EB%94%94%EC%95%84&searchYn=true&tabGubun=1
- 고칠 방향: 확인 필요 줄을 공개 허가번호 · 등급 사실 줄로 바꾸고 식약처 각주를 단다.

- 위치: `book/03-biostimulator/3-3-1-radiesse.md:37`
- 무엇: 국내 허가번호와 사용목적을 공개 식약처 검색과 제조사 한국어 IFU에서 확인할 수 있다. 일반형은 수허10-1238호이며 성인 안면부 주름 및 손등 볼륨 회복, (+)형은 수허17-91호이며 리도카인 포함 성인 안면부 주름 개선이다.
- 근거: 식약처 Radiesse 검색 결과 및 Merz 한국어 IFU, URL은 F03과 같다.
- 고칠 방향: 제품 식별을 먼저 한 뒤 해당 국내 허가의 사용목적을 ③에 쓴다.

- 위치: `book/03-biostimulator/3-2-1-juvelook.md:60`
- 무엇: KOS 원천의 옵션명은 쥬베룩 스킨 8cc를 `1Vial(8CC)`, 쥬베룩 볼륨 8cc를 `1병(8CC)`로 적어 바이알 수와 판매 단위 관계는 닫을 수 있다. 다만 실제 조제에 넣은 물의 양은 이 원천만으로 확정할 수 없다.
- 근거: `clinic_chat/data/kos/myeongdong-mapping-20261120-v3.json`의 `26-JBR-JBRSK-8CC`, `26-JBRBR-JBRBR-8CC`
- 고칠 방향: “8cc=1병”은 닫고, 명동점 실제 조제법만 좁혀 확인 필요로 남긴다.

### W02. “흔한/드문” 분류를 뒷받침하지 않는 출처가 있다

- 판정: **WARN — R05**
- 위치: `book/03-biostimulator/3-1-2-olidia.md:69-79`, `book/03-biostimulator/3-2-1-juvelook.md:72-82`
- 무엇: OLIDIA IFU와 쥬베룩 허가사항은 잠재 이상 사례를 열거하지만 해당 줄의 발생 빈도를 주지 않는다. 올리디아 본문도 스스로 “IFU에 빈도 수치 없음”이라고 적으면서 위 이상 사례를 “흔한” 아래에 둔다. 쥬베룩도 같은 구조다.
- 근거: OLIDIA Instructions for Use PRP-IFU-001 Rev.1 · https://dermatic.pl/media/catalog/product/o/l/olidia_ifu.pdf ; 쥬베룩 제허17-972호 허가사항 · https://emedi.mfds.go.kr
- 고칠 방향: 빈도 근거가 있는 사건만 흔한/드문으로 분류하거나, 고정 제목 아래에서 “허가 문서에 빈도 수치 없음”을 각 사건에 명확히 연결한다.

### W03. 래디어스 IFU의 추가 환자 선별 경고가 빠졌다

- 판정: **WARN — R05**
- 위치: `book/03-biostimulator/3-3-1-radiesse.md:99-108`
- 무엇: 인용한 RADIESSE (+) IFU에는 켈로이드 · 비후성 흉터 취약성의 안전성 미연구, 헤르페스 병력자의 재활성화 가능성, 선천성 메트헤모글로빈혈증 · G6PD 결핍 및 메트헤모글로빈 유발 약물 병용 시 위험-편익 평가가 있다. 본문에는 없다.
- 근거: RADIESSE (+) Lidocaine IFU, Precautions · https://radiesse.com/app/uploads/2024/04/instructions-for-use-radiesse-plus-lidocaine.pdf
- 고칠 방향: 제품 변형을 확정한 뒤 해당 변형에 적용되는 중요 주의사항을 ⑦에 추가한다.

### W04. 초록만 확인한 출처가 핵심 문장에 쓰였다

- 판정: **WARN — R02**
- 위치: `book/03-biostimulator/index.md:11,44`; `book/03-biostimulator/3-1-1-sculptra.md:17-18,36,63,100,118-122`; `book/03-biostimulator/3-1-compare.md:9,14`; `book/03-biostimulator/3-2-1-juvelook.md:23,31-32,67-68,80,99-100,113-117`; `book/03-biostimulator/3-3-1-radiesse.md:22,131`
- 무엇: `(초록만 확인)` 표기는 규격에 맞지만 R02상 모두 WARN이다. 특히 지속 · 주기 · 병행 시술 · 심각한 부작용과 같은 핵심 칸에 쓰인 문장은 전문 또는 더 높은 순위 자료로 교체하는 편이 안전하다.
- 근거: SPEC-001 §3.4 · §9 R02.
- 고칠 방향: 전문 공개 논문이나 허가/IFU로 교체한다. 전문을 못 열면 현재 표시를 유지하고 사용자에게 WARN으로 노출한다.

### W05. 일부 FDA PDF URL은 적힌 대소문자 그대로는 열리지 않는다

- 판정: **WARN — R02 출처 접근성**
- 위치: `book/03-biostimulator/3-1-1-sculptra.md:113-115`, `book/03-biostimulator/3-3-1-radiesse.md:128-129`
- 무엇: 직접 요청에서 `P030050S039C.pdf`, `...B.pdf`, `...D.pdf`, `P050052s049b.pdf`, `P050052S162B.pdf`가 404를 반환했다. FDA PMA 페이지와 검색에서 문서 번호로는 찾을 수 있었으므로 R02 FAIL 조건인 “문서 번호로도 못 찾음”에는 해당하지 않는다.
- 근거: FDA PMA P030050/S039 · https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P030050S039 ; FDA PMA P050052/S162 · https://www.accessdata.fda.gov/SCRIPTS/cdrh/cfdocs/cfpma/pma.cfm?ID=P050052S162
- 고칠 방향: 현재 FDA PMA 상세의 Labeling/Summary 링크를 다시 복사해 직접 열리는 URL로 갱신한다.

### W06. OLIDIA IFU는 제조사 문서지만 제3자 유통사 도메인에 있다

- 판정: **WARN — R02 출처 종류 · 지속성**
- 위치: `book/03-biostimulator/3-1-2-olidia.md:108`, `book/03-biostimulator/3-1-compare.md:21`
- 무엇: 문서 번호와 내용은 `PRP-IFU-001 Rev.1`로 식별되지만 URL은 제조사나 규제기관이 아닌 `dermatic.pl`이다.
- 근거: https://dermatic.pl/media/catalog/product/o/l/olidia_ifu.pdf
- 고칠 방향: 제조사 공식 또는 식약처 첨부 문서 URL이 있으면 교체하고, 없으면 문서 번호를 유지한 채 원문 보관 여부를 명확히 한다.

## 4. PASS 항목

- **PASS — R03 층 이름:** ②의 층 · 구조 명칭은 허용된 열두 이름 범위 안에서 쓰였고, 원문상 주입 평면과 큰 불일치는 찾지 못했다. `deep dermis`, `subdermal/subcutaneous`, `supraperiosteal`을 각각 진피 · 피하지방 · 골막 위로 설명했다.
- **PASS — R04 단위 수치:** 대조한 허가/IFU/논문 범위에서 바이알 · mL · 주사기, 재구성 양, 간격 수치의 전사 오류는 찾지 못했다. KOS 단위도 원천의 `kos_unit`과 맞았다.
- **PASS — R06 어투:** 의문문, 2인칭, 금지 광고어, 권유형 문장은 찾지 못했다. 교과서 평서와 개조식은 대체로 지켰다.
- **PASS — 비교표 일치:** `3-1-compare.md`의 두 행은 각 항 본문의 요약과 대체로 일치했다. 다만 F04의 ⑧ 분류 오류는 표에도 그대로 이어졌다.
- **PASS — 항 나눔:** 스컬트라와 올리디아는 별도 허가 · 제조 제품으로 분리했고, 올리디아 120/365와 쥬베룩 스킨/볼륨은 같은 허가 안의 라인업 표로 묶었다. 현재 공개 자료 범위에서는 D4 · D13-④에 맞는다. 래디어스 일반형/(+)형 식별 문제는 F03으로 분리했다.
- **PASS — 그림:** `img/REQUESTS.md`, 본문 그림 참조, 그림 파일이 모두 없다. 따라서 요청-본문 불일치는 없고 이번 검수에서 R08 재검수 대상도 없다.

## 5. 재검수 조건

- F01~F04를 수정하고 `uv run scripts/check.py book/03-biostimulator` 실패 0을 다시 확인해야 한다.
- 제품 식별이 필요한 래디어스는 명동점 사용 모델 확인 전까지 일반형과 (+)형을 한 제품 사실로 합치지 않는다.
- W01의 공개 허가 정보는 닫고, 초록만 확인한 핵심 근거와 제3자 호스팅 IFU는 가능한 범위에서 상위 출처로 교체한다.
- 위 조건을 충족한 뒤 R01 · R02 · R05 · R07 · R09 중심으로 재검수한다.
