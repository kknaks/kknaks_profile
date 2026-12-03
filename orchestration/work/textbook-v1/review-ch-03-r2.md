# 03-biostimulator 2회차 검수 보고서

- 검수일: 2026-12-03
- 대상: `book/03-biostimulator/` 전체 중 1회차 지적 수정부와 인접 회귀
- 기준: SPEC-001 §9 R01~R16 · §10, `_RESUME.md` §2, `baseline-toc.md` §2 · §4
- 종합 판정: **FAIL**
- 기계 검사: `uv run scripts/check.py book/03-biostimulator` **PASS (종료 코드 0, 실패 0건)**

## 1. 재검수 범위

- 1회차의 FAIL 4건과 WARN 6건을 10/10건 다시 판정했다. 수정된 문장과 인접한 우선 검수 사실 62/62줄을 허가사항·IFU·논문 원문과 다시 대조했다. 수정되지 않은 구간은 1회차의 직접 대조 범위 164/266줄을 승계했다.
- 이번 회차에 다시 연 핵심 원문은 Sculptra AU IFU, RADIESSE 일반형·(+) 국내 사용자 설명서, RADIESSE(+) 미국 IFU, 올리디아 제조사 제품 정보·제품 표, 식약처 의료기기 검색 결과다.
- 현재 원고와 이번 디스패치 인박스에 집필 워커의 `이견` 표기는 없었다.
- `img/REQUESTS.md`와 그림 파일은 없으므로 R08 재검수 대상은 없다.

## 2. 1회차 지적별 결과

| 1회차 지적 | 2회차 판정 | 확인 결과 |
|---|---|---|
| F01 장 전체의 지연 효과 일반화 | **PASS** | `index.md:14-18`이 조직 재형성은 수주에 걸리지만 스컬트라의 물·부기, 쥬베룩의 HA, 래디어스의 CMC에 따른 즉시 변화가 제품별로 다름을 분리했다. |
| F02 스컬트라 대상자 경고 누락 | **PASS** | `3-1-1-sculptra.md:97-101`에 18세 미만, 임신·수유, 출혈·항응고제, 자가면역·면역억제, 헤르페스 주의를 AU IFU 문언에 맞게 추가했다. |
| F03 래디어스 일반형과 (+) 혼합 | **PASS** | `3-3-1-radiesse.md:49-64,117-130`이 명동점 모델을 확인 필요로 남기고 두 국내 허가·성분·사용목적·금기를 라인업 표와 제품별 문장으로 나눴다. |
| F04 ⑧에 사후관리·치료·상호작용 미연구를 넣음 | **FAIL 잔존** | 마사지와 결절 치료 증례는 ⑦로 옮겼지만 햇빛·온도 노출과 항응고제 복용이 ⑧에 남았다. 아래 F01 참조. |
| W01 공개 자료로 닫을 수 있는 확인 필요 | **PASS(기존 3곳)** | 올리디아 허가번호·등급, 래디어스 국내 두 모델, 쥬베룩 8cc=1병을 각각 `3-1-2:39-40`, `3-3-1:49-55`, `3-2-1:60`에서 닫았다. 다만 수정 중 새로 생긴 올리디아 365 확인 필요는 W01에 적었다. |
| W02 빈도 없는 이상 사례의 흔한/드문 분류 | **PASS** | `3-1-2:73-76`, `3-2-1:75-76`이 빈도 자료가 없음을 사건 목록에 명시했다. 고정 소제목 아래에서 근거 없는 빈도 단정을 하지 않는다. |
| W03 래디어스 추가 환자 선별 경고 누락 | **PASS** | `3-3-1:122-125`에 메트헤모글로빈·G6PD, 켈로이드·반흔, 헤르페스, 임신·수유·미성년 주의를 국내외 IFU와 맞게 추가했다. |
| W04 초록만 확인한 출처 | **WARN 잔존** | `(초록만 확인)` 출처가 12개 정의에 남아 있다. R02상 의무 WARN이다. |
| W05 FDA PDF 직접 URL 404 | **WARN 잔존** | 5개 직접 PDF URL이 이번 재검수에서도 HTTP 404였다. 문서 번호로는 찾을 수 있어 FAIL은 아니다. |
| W06 제3자 도메인의 OLIDIA IFU | **WARN 잔존** | `dermatic.pl`의 제조사 문서 사본을 계속 사용한다. 문서 번호는 식별되지만 공식 제조사·규제기관 호스팅이 아니다. |

## 3. FAIL

### F01 — R11 · ⑧에 시술이 아닌 노출·약물 복용이 남음

- 위치: `book/03-biostimulator/3-1-1-sculptra.md:116`; `book/03-biostimulator/3-1-2-olidia.md:105`; `book/03-biostimulator/3-1-compare.md:10`; `book/03-biostimulator/3-2-1-juvelook.md:107`; `book/03-biostimulator/3-3-1-radiesse.md:142,144-145`
- 판정: **FAIL — R11 칸 경계, 1회차 F04 부분 잔존**
- 무엇: SPEC §4의 ⑧은 `- <시술 이름>: <이유>` 형식으로 실제 병행 시술만 적는 칸이다. 현재 햇빛·자외선·열·극단적 온도 노출, 아스피린·와파린·항응고제 복용이 “같이 받으면 안 되는 시술” 아래에 있다. 래디어스 142줄도 제모·레이저·박피와 자외선 노출을 한 줄에 섞었다. 올리디아 비교표는 같은 분류 오류를 ⑧ 요약에서 반복한다.
- 근거: SPEC-001 §4 ⑧. 원문도 이 항목들을 병행 시술이 아니라 주의사항으로 분류한다. Sculptra AU IFU `Precautions`는 햇빛·UV·극단적 온도 노출을 피하도록 하고, RADIESSE(+) 국내 사용자 설명서 `주의사항`은 아스피린·와파린 복용 시 멍·출혈 증가와 햇빛·열 노출 최소화를 각각 적는다. [Sculptra AU IFU](https://www.galderma.com/sites/default/files/2026-09/Sculptra%20IFU_AU_August%202026.pdf), [RADIESSE(+) 국내 사용자 설명서](https://www.ifu.merzaesthetics.com/products/download/53895/RADIESSE%C2%AE-%28%2B%29%20Lidocaine-KR-V02-01-APR-2025.pdf), [RADIESSE(+) 미국 IFU](https://radiesse.com/app/uploads/2024/04/instructions-for-use-radiesse-plus-lidocaine.pdf)
- 고칠 방향: 노출·복약 주의는 ⑦ 금기·주의로 옮긴다. 래디어스 142줄은 제모·레이저·박피만 ⑧에 남기고 자외선 노출을 분리한다. 각 항의 ⑧에는 직접 근거가 있는 실제 시술만 두거나, 없으면 고정 형식의 `〔확인 필요〕` 한 줄을 둔다. `3-1-compare.md:10`도 수정된 올리디아 본문과 맞춘다.

## 4. WARN

### W01 — R09 · 올리디아 365의 국내 모델명은 공개 제조사 자료로 닫을 수 있음

- 위치: `book/03-biostimulator/3-1-2-olidia.md:41`
- 판정: **WARN — R09**
- 무엇: “올리디아 365의 국내 허가 제품명”을 확인 필요로 남겼지만 제조사 공식 제품 정보는 허가 모델명을 `올리디아(Olidia)`, `올리디아 240`, `올리디아 120`으로 공개한다. 같은 제조사의 제품 표는 `올리디아(Olidia)`의 용량이 365mg임을 보여 준다. 즉 명동점의 “올리디아 365”는 국내 허가 모델명 `올리디아`의 용량 구분으로 설명할 수 있다.
- 근거: (주)피알피사이언스 공식 올리디아 제품 정보의 `[모델명]`과 제품 표. [올리디아 공식 제품 정보](https://olidia.co.kr/page/sub_01_01.php), [PRP SCIENCE 제품 표](http://www.prpscience.co.kr/products/olidia/all)
- 고칠 방향: 확인 필요를 “국내 허가 모델명은 올리디아이며 제조사 제품 표의 용량은 365mg이다. 명동점 진료항목은 이를 올리디아 365로 부른다”처럼 허가명과 병원명을 분리한 사실 줄로 닫는다.

### W02 — R02 · 초록만 확인한 출처가 남음

- 위치: `book/03-biostimulator/index.md:48`; `book/03-biostimulator/3-1-1-sculptra.md:126-130`; `book/03-biostimulator/3-1-compare.md:14`; `book/03-biostimulator/3-2-1-juvelook.md:115-119`; `book/03-biostimulator/3-3-1-radiesse.md:154`
- 판정: **WARN — R02 의무 경고**
- 무엇: 초록만 확인한 출처 12개 정의가 원리, 적응증, 효과, 합병증, 병행 시술 문장에 쓰인다. 표기 자체는 SPEC에 맞지만 전문 대조 전에는 WARN이다.
- 근거: SPEC-001 §3.4, §9 R02. 각 PMID는 원고의 출처 정의에 적혀 있다.
- 고칠 방향: 전문 공개 논문이나 허가·IFU로 교체할 수 있는 문장은 상위 출처로 바꾼다. 전문을 확보하지 못하면 현재 표시와 WARN을 유지한다.

### W03 — R02 · FDA 직접 PDF 링크 5개가 여전히 404

- 위치: `book/03-biostimulator/index.md:47`; `book/03-biostimulator/3-1-1-sculptra.md:121-123`; `book/03-biostimulator/3-1-compare.md:15,17,19`; `book/03-biostimulator/3-3-1-radiesse.md:151-152`
- 판정: **WARN — R02 출처 접근성**
- 무엇: `P030050S039C.pdf`, `P030050S039B.pdf`, `P030050S039D.pdf`, `P050052s049b.pdf`, `P050052S162B.pdf`가 이번 회차에도 HTTP 404를 반환했다. FDA PMA 문서 번호로는 추적할 수 있으므로 “문서 번호로도 못 찾음”인 FAIL 조건은 아니다.
- 근거: [FDA P030050/S039](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P030050S039), [FDA P050052/S049](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P050052S049), [FDA P050052/S162](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P050052S162)
- 고칠 방향: 현재 PMA 상세 페이지의 Labeling·SSED 링크를 다시 복사해 직접 열리는 주소로 갱신한다.

### W04 — R02 · OLIDIA IFU가 제3자 유통사 도메인에 있음

- 위치: `book/03-biostimulator/3-1-2-olidia.md:112`; `book/03-biostimulator/3-1-compare.md:21`; `book/03-biostimulator/index.md:53`
- 판정: **WARN — R02 출처 종류·지속성**
- 무엇: `PRP-IFU-001 Rev.1` 문서 자체는 열리고 제조사 문서로 식별되지만 호스팅은 제조사·규제기관이 아닌 `dermatic.pl`이다.
- 근거: [현재 OLIDIA IFU 사본](https://dermatic.pl/media/catalog/product/o/l/olidia_ifu.pdf), [제조사 공식 제품 정보](https://olidia.co.kr/page/sub_01_01.php)
- 고칠 방향: 제조사 또는 식약처가 호스팅한 같은 문서를 찾으면 URL을 교체한다. 찾지 못하면 문서 번호와 제3자 사본임을 유지한다.

## 5. 나머지 항목 판정

- **PASS — R01·R05 수정부 사실:** 스컬트라 대상자 경고, 래디어스 두 국내 모델의 성분·사용목적·금기, 제품별 주의사항은 다시 연 공식 IFU와 일치했다.
- **PASS — R03 층:** 수정부에서 새로 추가된 층 이름은 없고, 기존 ②는 열두 이름 범위와 원문 주입 평면을 유지한다.
- **PASS — R04 단위:** 수정부의 올리디아·쥬베룩·래디어스 수치에 전사 회귀를 찾지 못했다. KOS 원장 의존 단위는 이번 회차에 바뀌지 않아 1회차 판정을 승계했다.
- **PASS — R06·R07 문체:** 의문문·광고 어투·권유형이 없고 개조식을 유지한다.
- **PASS — R08 그림:** 그림 요청과 그림 파일이 없어 본문-그림 불일치가 없다.
- **PASS — R10·R15 항 나눔:** PLLA·PDLLA·CaHA 절과 제품 항 구분은 유지됐다. 래디어스 일반형과 (+)는 같은 제조원의 CaHA 라인업으로 제품별 차이를 표에서 분리해 D4에 맞는다.
- **PASS — R12 비교표:** F01에서 적은 올리디아 ⑧ 분류를 제외하면 비교표는 수정된 항 본문과 일치한다.
- **PASS — R14 적응증 갈래:** 국내 허가와 그 밖의 쓰임 구분에 새 회귀가 없다.
- **PASS — R16 title·hub:** front matter와 배정은 수정되지 않았고 1회차의 원장 대조 PASS를 승계했다.

## 6. 결론

1회차 F01~F03과 W01의 기존 3곳, W02, W03은 해소됐다. 그러나 F04는 사후관리 일부만 옮겨 ⑧ 칸에 햇빛·온도 노출과 항응고제 복용이 남았으므로 R11 FAIL 1건이 지속된다. F01을 고친 뒤 기계 검사부터 다시 실행하면 되며, W01~W04는 장을 막지 않지만 코디가 사용자에게 노출해야 한다.
