# `_shared` 장 검수 리포트

- 검수일: 2026-12-03
- 검수 범위: `book/_shared/index.md`, `a-anesthesia.md`, `c-terms-units.md` 및 하위 `compare/`, `img/` 유무
- 종합 판정: **PASS** — 적용 완료 조건 기준 FAIL 0건, WARN 7건. 별도 안전성 보강 메모 1건.
- 기계 검사: `uv run scripts/check.py book/_shared` 종료 코드 0, 출력된 실패 0건.
- 출처 대조 범위: 각주가 붙은 사실 문장과 표 데이터 행 138/138줄(A 90줄, C 48줄)을 출처 묶음별로 대조했다. 원리, 닿는 층, 단위, 효과, 부작용·금기, 수치와 단정 문장을 우선 확인했다.

## 지적

1. `book/_shared/a-anesthesia.md:153` · **WARN** · R02 · `Topical, Local, and Regional Anesthesia and Anesthetics`, StatPearls/PubMed, https://pubmed.ncbi.nlm.nih.gov/28613644/ · A-1의 분류·기전 설명에 쓰인 출처가 `(초록만 확인)`으로 표시되어 있다. **고칠 방향:** 공개 전문 또는 허가사항처럼 본문까지 확인 가능한 근거로 교체·보강한다.
2. `book/_shared/a-anesthesia.md:159` · **WARN** · R02 · `Supraorbital Nerve Block`, StatPearls/PubMed, https://pubmed.ncbi.nlm.nih.gov/30725622/ · 안와상신경 차단술의 해부학적 범위를 뒷받침하는 출처가 `(초록만 확인)`이다. **고칠 방향:** 공개 전문이나 표준 해부학·술기 문헌으로 교체·보강한다.
3. `book/_shared/a-anesthesia.md:160` · **WARN** · R02 · `Infraorbital Nerve Block`, StatPearls/PubMed, https://pubmed.ncbi.nlm.nih.gov/29763056/ · 안와하신경 차단술의 해부학적 범위를 뒷받침하는 출처가 `(초록만 확인)`이다. **고칠 방향:** 공개 전문이나 표준 해부학·술기 문헌으로 교체·보강한다.
4. `book/_shared/a-anesthesia.md:161` · **WARN** · R02 · `Mental Nerve Block`, StatPearls/PubMed, https://pubmed.ncbi.nlm.nih.gov/29489259/ · 이신경 차단술의 해부학적 범위를 뒷받침하는 출처가 `(초록만 확인)`이다. **고칠 방향:** 공개 전문이나 표준 해부학·술기 문헌으로 교체·보강한다.
5. `book/_shared/a-anesthesia.md:162` · **WARN** · R02 · `Local Anesthetic Toxicity`, StatPearls/PubMed, https://pubmed.ncbi.nlm.nih.gov/29763139/ · 국소마취제 전신독성의 초기 증상·중증 진행 설명에 쓰인 출처가 `(초록만 확인)`이다. **고칠 방향:** 공개 전문이나 독성 대응 지침으로 교체·보강한다. 문서에 함께 인용된 2026년 IPSIS 응급 프로토콜(https://pmc.ncbi.nlm.nih.gov/articles/PMC13276539/)로 뒷받침 가능한 범위는 그 근거에 직접 연결한다.
6. `book/_shared/c-terms-units.md:60` · **WARN** · R09 · `Soprano Titanium Special Edition Operator's Manual`, Alma Lasers, https://www.medsystems.com.br/wp-content/uploads/2024/10/SOPRANO-TITANIUM-SE-Manual.pdf · 공개된 운용 설명서는 화면의 kJ를 격자에 전달된 누적 에너지(`invested energy`)와 남은 에너지로 설명하므로 소프라노 부분은 공개 출처로 닫을 수 있다. **고칠 방향:** 소프라노와 포트라를 분리하고, 소프라노는 “격자에 전달된 누적 에너지”로 정리해 설명서 쪽수를 붙인다. 포트라는 제조사 IFU를 확보할 때까지 확인 필요를 유지한다.
7. `book/_shared/c-terms-units.md:87` · **WARN** · R09 · Fabi et al., `Safety and Efficacy of Synchronous Ultrasound Parallel Beam Technology`, https://pmc.ncbi.nlm.nih.gov/articles/PMC11936699/ · 공개 전문은 한 펄스 때 일곱 변환자가 동시에 활성화되고 펄스 지속 시간이 5초라고 설명하므로 공개 출처로 확인 필요를 닫을 수 있다. **고칠 방향:** “1 pulse는 7개 변환자가 동시에 한 번 활성화되는 단위”처럼 출처가 말하는 범위까지만 정의하고 해당 논문을 각주로 단다.

## 안전성 보강 메모

- `book/_shared/a-anesthesia.md:38` · **WARN(비차단)** · R05 — SPEC §10에서 `_shared` 완료 조건에는 R05가 적용되지 않으므로 종합 판정을 막지 않는다 · 식품의약품안전처 `엠라5%크림 허가사항`, https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=199403237 · 현재 부작용 단락은 흔한 국소반응과 메트헤모글로빈혈증 위험군을 설명하지만, 국내 허가사항의 드문 전신 알레르기 반응·아나필락시스 쇼크와 중증 메트헤모글로빈혈증의 경련·혼수·부정맥·사망 가능성은 드러내지 않는다. **고칠 방향:** 비전공 독자가 중증 징후를 놓치지 않도록 드물지만 즉시 대응해야 하는 중대 이상반응을 한 문장으로 보강한다.

## 항목별 판정

- R01 내용 정확성: **PASS**. 확인한 원리·해부학적 범위·용량·단위·금기·이상반응·응급용량에서 출처와 반대되는 서술이나 수치 오류를 찾지 못했다.
- R02 출처 일치: **PASS(위 WARN 5건)**. FDA·DailyMed·MFDS·ASA·법령·NIST/BIPM·CFR·공개 논문의 본문 또는 표시된 초록 범위와 문장을 대조했다.
- R06/R07 문체·개조식: **PASS**. 교과서 평서형·개조식이며 독자 대상 의문문, 광고성 최상급, 구매 유도 표현이 없다.
- R08 그림: **해당 없음**. `_shared` 아래 `img/REQUESTS.md`와 그림 파일이 없다.
- R09 확인 필요: **PASS(위 WARN 2건)**. 공개 출처로 닫을 수 있는 두 항목을 제시했다. `shot`의 기기별 정의, 명동점 `개` 단위, 포트라 kJ는 현재 확보한 공개 근거만으로 단일 정의를 확정하지 않았다.
- R13 제외 항목: **PASS**. 가격, 행사, 임시 공지, 근거 없는 시술 권유가 없다.
- 항 나눔: **PASS**. A-1 도포마취, A-2 주사마취, A-3 수면마취가 원리·투여 방식에 따라 분리되어 있고, C는 용어·단위 부록으로 묶인 구조가 적절하다. 비교표와 그림 요청은 없다.
- KOS 정합성: **PASS**. 명동점 매핑 v3의 마취 3항목 단위 공란·허브 비대상과 C의 단위 분류를 대조했다.

## 접근 제한과 미결

- `book/_shared/a-anesthesia.md:158`의 식품의약품안전처 리도카인 상세 페이지는 검수 도구에서 동적 페이지 본문을 직접 추출하지 못했다. 품목번호와 1% 제형·허가 용량 값은 제조사 공개 품목 정보 및 미국 FDA 리도카인 허가사항과 교차 확인했으며, 서로 어긋나는 값은 발견하지 못했다.
- 기존에 깨진 무관한 검사 실패는 없었다.
- 저장소 파일은 수정하지 않았다.
