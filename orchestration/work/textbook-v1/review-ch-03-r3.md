# 03 콜라겐 자극제 3회차 검수 보고서

- 검수일: 2026-12-03
- 대상: `book/03-biostimulator/` 전체 중 2회차 지적 수정부와 인접 회귀
- 기준: SPEC-001 §9 R01~R16 · §10, `_RESUME.md` §2, `baseline-toc.md` §2 · §4
- 종합 판정: **PASS (FAIL 0 · WARN 3)**

## 1. 기계 검사와 재검수 범위

- `uv run scripts/check.py book/03-biostimulator`: **PASS (종료 코드 0, 실패 0건)**.
- 2회차의 FAIL 1건과 WARN 4건을 **5/5건** 다시 판정했다. 수정부와 인접한 우선 사실 **36/36줄**을 실제 IFU·제조사 자료·FDA URL과 대조했고, 바뀌지 않은 구간은 2회차의 62/62줄 및 1회차의 164/266줄 대조 결과를 승계했다.
- 다시 연 핵심 원문: Sculptra AU IFU, RADIESSE(+) 미국 IFU, OLIDIA IFU `PRP-IFU-001 Rev.1`, 올리디아 제조사 제품 정보·제품 표, FDA 직접 PDF URL 5개.
- 현재 원고와 이번 디스패치 인박스에서 집필 워커의 별도 `이견` 표기는 발견되지 않았다.
- `img/REQUESTS.md`와 그림 파일이 없으므로 R08 재검수 대상은 없다.

## 2. 2회차 지적별 재판정

| 2회차 지적 | 3회차 판정 | 확인 결과 |
|---|---|---|
| F01 · R11 · ⑧ 칸 경계 | **PASS** | 햇빛·자외선·온도 노출과 항응고제 복용은 각 제품의 ⑦ 금기·주의로 이동했다. `3-1-1-sculptra.md:103,113-116`, `3-1-2-olidia.md:96-107`, `3-2-1-juvelook.md:96-108`, `3-3-1-radiesse.md:130-146`의 ⑧에는 실제 병행 시술 또는 근거 미확인 표기만 남았다. `3-1-compare.md:10`도 수정된 올리디아 본문과 일치한다. |
| W01 · R09 · 올리디아 365 모델명 | **PASS** | `3-1-2-olidia.md:39-42`가 국내 허가 제품명·제조사 모델명과 명동점 명칭을 분리했다. 제조사 제품 정보는 모델명 `올리디아(Olidia)`를, 제조사 제품 표는 그 모델의 용량 `365mg`을 공개한다. |
| W02 · R02 · 초록만 확인 | **WARN 유지** | `(초록만 확인)` 출처 정의 12개가 남아 있다. 아래 W01 참조. |
| W03 · R02 · FDA PDF 404 | **WARN 유지** | 직접 PDF URL 5개가 2026-12-03 재확인에서도 모두 HTTP 404였다. 아래 W02 참조. |
| W04 · R02 · 제3자 OLIDIA IFU | **WARN 유지** | 문서는 열리지만 계속 제3자 유통사 `dermatic.pl`에 호스팅되어 있다. 아래 W03 참조. |

## 3. 남은 WARN

### W01 — 초록만 확인한 출처 12개

- 위치: `book/03-biostimulator/index.md:48`; `book/03-biostimulator/3-1-1-sculptra.md:126-130`; `book/03-biostimulator/3-1-compare.md:14`; `book/03-biostimulator/3-2-1-juvelook.md:116-120`; `book/03-biostimulator/3-3-1-radiesse.md:155`
- 판정: **WARN · R02**
- 무엇: 원리·효과·합병증·병행 시술 문장에 쓰인 출처 정의 12개가 `(초록만 확인)`으로 남아 있다. 표기는 SPEC에 맞지만 전문을 대조하지 못한 출처는 의무 WARN이다.
- 근거: SPEC-001 §3.4, §9 R02; 각 원고 출처 정의의 PubMed PMID.
- 고칠 방향: 전문 공개 논문이나 허가·IFU로 대체할 수 있는 문장은 상위 출처로 바꾼다. 전문을 확보하지 못하면 현재 한계 표기와 WARN을 유지한다.

### W02 — FDA 직접 PDF URL 5개가 404

- 위치: `book/03-biostimulator/index.md:47`; `book/03-biostimulator/3-1-1-sculptra.md:121-123`; `book/03-biostimulator/3-1-compare.md:15,17,19`; `book/03-biostimulator/3-3-1-radiesse.md:152-153`
- 판정: **WARN · R02**
- 무엇: `P030050S039C.pdf`, `P030050S039B.pdf`, `P030050S039D.pdf`, `P050052s049b.pdf`, `P050052S162B.pdf`가 실제 요청에서 모두 HTTP 404를 반환했다. 문서 번호로 자료를 식별할 수 있어 “문서 번호로도 못 찾음”인 FAIL 조건은 아니다.
- 근거: FDA PMA 문서 P030050/S039, P050052/S049, P050052/S162; 현재 원고의 `accessdata.fda.gov/cdrh_docs/` URL 5개.
- 고칠 방향: FDA PMA 검색에서 현재 Labeling·SSED 파일을 다시 찾아 직접 열리는 주소로 바꾼다. 찾지 못하면 문서 번호를 유지하고 접근 불가 사실을 각주에 표시한다.

### W03 — OLIDIA IFU가 제3자 도메인에 있음

- 위치: `book/03-biostimulator/index.md:53`; `book/03-biostimulator/3-1-2-olidia.md:113`; `book/03-biostimulator/3-1-compare.md:21`
- 판정: **WARN · R02**
- 무엇: `PRP-IFU-001 Rev.1`은 열리고 제조사 문서임을 확인할 수 있지만 제조사·규제기관이 아니라 폴란드 유통사 `dermatic.pl`에서 제공한다.
- 근거: 현재 IFU 사본 https://dermatic.pl/media/catalog/product/o/l/olidia_ifu.pdf; 제조사 공식 제품 정보 https://olidia.co.kr/page/sub_01_01.php.
- 고칠 방향: 제조사 또는 식약처가 호스팅한 같은 문서를 확보하면 URL을 교체한다. 확보하지 못하면 문서 번호와 제3자 사본이라는 한계를 유지한다.

## 4. 수정부 사실·회귀 확인

- **PASS · R01/R11:** Sculptra AU IFU는 햇빛·UV·극단 온도를 시술 뒤 주의로, 레이저·화학 박피를 진피 반응 기반 시술로 나눈다. 원고 `3-1-1-sculptra.md:103,115-116`도 같은 경계를 따른다.
- **PASS · R01/R11:** RADIESSE(+) IFU는 아스피린·와파린, 햇빛·열 노출을 주의사항으로 두고 레이저·박피 등 병행 진피 치료를 별도로 다룬다. 원고 `3-3-1-radiesse.md:131-146`의 이동 결과가 원문과 일치한다.
- **PASS · R01/R09:** 제조사 공식 올리디아 정보는 모델명 `올리디아·올리디아 240·올리디아 120`을, 공식 제품 표는 기본 모델 용량 365mg과 120 모델 용량 121.7mg을 공개한다. `3-1-2-olidia.md:41-42,54-55`와 일치한다.
- **PASS · R12:** PLLA 비교표의 올리디아 ⑧은 근거 미확인으로 바뀌어 본문의 ⑧과 일치한다. 다른 수정부 비교 요약에서도 새 불일치를 찾지 못했다.
- **PASS · R03/R04/R05:** 수정부에서 층·수치·금기 내용의 새 전사 오류나 누락을 찾지 못했다.
- **PASS · R06/R07:** 의문문·광고 어투·권유형 회귀가 없고 개조식 구조를 유지한다. 검색된 물음표는 URL 쿼리 문자열뿐이다.
- **PASS · R10/R15/R16:** PLLA·PDLLA·CaHA 절 및 라인업 구분, title·hub 배정은 바뀌지 않았고 이전 PASS를 유지한다.
- 기존에 깨져 있던 무관한 실패: 없음.

## 5. 결론

- 기계 검사 **PASS**, 3회차 검수 **PASS (FAIL 0 · WARN 3)**.
- 2회차 R11 FAIL과 공개 제조사 자료로 닫을 수 있던 올리디아 365 WARN은 해소됐다.
- 남은 WARN 3건은 출처 열람 수준·접근성·호스팅 문제이며 장 진행을 막지 않는다. 코디가 사용자에게 WARN 목록을 보이면 SPEC §10 완료 조건을 충족한다.
