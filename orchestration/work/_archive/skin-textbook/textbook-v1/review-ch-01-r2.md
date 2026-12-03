# 01-toxin 장 2차 검수

- 검수일: 2026-12-03
- 최종 판정: **PASS (WARN 1묶음)**
- 기계 검사: `uv run scripts/check.py book/01-toxin` 종료 코드 0, 실패 0.
- 재검수 범위: 1차 FAIL 5건·WARN 3건의 직접 지적 21/21줄을 먼저 항목별로 확인하고 수정 주변과 비교표를 보았다. 1차에서 우선 사실 줄 165/273줄을 출처와 대조했으므로 나머지 전체를 처음부터 다시 열지는 않았다. 이번 회차에는 Hu 턱밑샘 해부 원문, Eilertsen 손·발 다한증 원문, Zhou 승모근 초록, DailyMed BOTOX·XEOMIN 허가사항을 다시 열어 수정 내용을 대조했다.
- 그림 검수: `img/1-5-salivary-glands.svg`의 수정 시각은 2026-12-03 15:30:17이며, Chrome 1600×1000 PNG(`/tmp/review-ch01-r2-render/1-5-salivary-glands.png`)로 재렌더했다. `해부 연구 후보 구역`·20~35%·1.5 cm·2.0 cm·14개 범위 밖·임상 확인이 모두 보이고 글자 겹침·잘림이 없어 그림 수정 대기 상태가 아니다.

## 1차 FAIL 재판정

### F01 · 큐레이션의 공개 근거 없는 구성·부위·제품 단정

- `book/01-toxin/1-6-curation.md:16-17,21,26,28-29,33-34,45-47,54`; `book/01-toxin/1-compare.md:15` · **PASS**
- 확인: 병원 상품 설명만 있던 구성·닿는 층·부위·제품·효과는 모두 `〔확인 필요: … 병원 확인 필요〕`로 바뀌었다. `1-6-curation.md:25-29`는 큐레이션 묶음 자체를 허가 적응증으로 두지 않고 `해당 없음`과 병원 확인이 필요한 그 밖의 쓰임으로 구분한다. 비교표도 같은 범위를 유지한다.
- 근거: baseline-toc §4의 `1-6 큐레이션` 결정; [BOTOX 국내 허가사항 · 식약처 의약품안전나라](https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200804190); [XEOMIN 국내 허가사항 · 식약처 의약품안전나라](https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200904004).
- 남은 방향: 구성은 공개 출처로 닫을 수 없으므로 병원 확인 전까지 현재 확인 필요 표기를 유지한다.

### F02 · 비교표가 발바닥을 A형 톡신 근거처럼 요약

- `book/01-toxin/1-compare.md:13`; `book/01-toxin/1-4-hyperhidrosis.md:34` · **PASS**
- 확인: 비교표가 `손(A형 연구) · 발(B형 연구만 확인되어 A형 근거 확인 필요)`로 고쳐져 본문과 일치한다.
- 근거: [Eilertsen et al., Botulinum Toxin A and B for Palmoplantar Hyperhidrosis · PMC10965841](https://pmc.ncbi.nlm.nih.gov/articles/PMC10965841/) — 손에는 BTX-A와 BTX-B를, 발바닥에는 BTX-B만 사용했다.
- 남은 방향: 발바닥 A형 근거를 찾기 전에는 현재 제한 문구를 유지한다.

### F03 · 턱밑샘 20~35%를 조건 없는 안전 구역으로 단정

- `book/01-toxin/1-5-salivary.md:21,52-58`; `book/01-toxin/img/REQUESTS.md:48-53`; `book/01-toxin/img/1-5-salivary-glands.svg:36-52` · **PASS**
- 확인: 본문은 20~35%를 `한 사체 해부 연구의 주사 후보 구역`으로 낮췄고, 아래턱 아래 1.5 cm·피부에서 2.0 cm 깊이 조건과 해부 표본 14개가 범위를 벗어났다는 한계를 함께 적는다. 실제 위치는 초음파 같은 임상 확인으로 따로 보도록 했다. REQUESTS와 렌더된 SVG도 `안전 구역`을 쓰지 않고 같은 수치·한계를 표시한다.
- 근거: [Hu et al., Anatomical Guidelines and Technical Tips for Neck Aesthetics with Botulinum Toxin · PMC11436334](https://pmc.ncbi.nlm.nih.gov/articles/PMC11436334/) — 사체 34개, 20~35%, 1.5 cm, 2.0 cm 조건과 14개 범위 이탈을 함께 설명한다.
- 남은 방향: 없음. 현재의 후보 구역·임상 확인 표현을 유지한다.

### F04 · 윤곽 ②에 허용 밖 구조와 부작용 혼재

- `book/01-toxin/1-2-contour.md:25-31,81-88` · **PASS**
- 확인: ②에는 허용된 이름인 `근육`만 남고, 피부-갈비뼈 깊이와 기흉 위험은 ⑦로 이동했다.
- 근거: SPEC-001 §4 ②·⑦; [Hu et al. · PMC11436334](https://pmc.ncbi.nlm.nih.gov/articles/PMC11436334/).
- 남은 방향: 없음.

### F05 · 침샘 ②에 해부 구역·크기 혼재

- `book/01-toxin/1-5-salivary.md:27-33,44-58` · **PASS**
- 확인: ②는 `침샘(귀밑샘 · 턱밑샘)`으로 제한됐고 턱밑 삼각·크기·후보 구역 설명은 ④로 이동했다.
- 근거: SPEC-001 §4 ②·④; [XEOMIN Prescribing Information · DailyMed](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3f35d6e0-3450-4abc-a0da-cc7b277e7c6e); [Hu et al. · PMC11436334](https://pmc.ncbi.nlm.nih.gov/articles/PMC11436334/).
- 남은 방향: 없음.

## 1차 WARN 재판정

### W01 · 원문 전체가 아닌 초록만 확인한 출처

- `book/01-toxin/1-1-wrinkle.md:119`; `book/01-toxin/1-2-contour.md:114-116`; `book/01-toxin/1-3-skin.md:106`; `book/01-toxin/1-4-hyperhidrosis.md:101-102,104`; `book/01-toxin/1-5-salivary.md:111` 및 비교표의 재사용 각주 · **WARN 유지 · R02**
- 무엇: `(초록만 확인)` 고유 출처가 1차 12개에서 9개로 줄었다. 비교표 재사용을 포함한 정의 출현은 14건이지만 고유 문서는 9개다. 수정된 문장들은 초록에 직접 나온 범위를 넘지 않으나 방법·조건 전체를 대조하지 못했다.
- 근거: 각 줄의 PubMed 초록과 SPEC-001 §9 R02.
- 고칠 방향: 원문을 확보하면 본문 수치·기법을 다시 대조하고 표시를 갱신한다. 원문 확보 전에는 초록에 없는 세부를 더하지 않는다.

### W02 · 승모근 추적 기간을 효과 지속처럼 배치

- `book/01-toxin/1-2-contour.md:63-71` · **PASS**
- 확인: 4~12개월 값은 고정 라벨 `지속`에서 빠지고 `추적 관찰 기간이며 효과 지속 기간이 아니다`라고 명시됐다. `지속`은 별도 확인 필요로 남았다.
- 근거: [Zhou et al., Efficacy and Safety of Botulinum Toxin Type A Injection in Patients with Bilateral Trapezius Hypertrophy · PMID 30206648](https://pubmed.ncbi.nlm.nih.gov/30206648/) — 초록은 4~12개월을 follow-up duration으로만 보고한다.
- 남은 방향: 없음.

### W03 · 선택적 마비·위축 문장 중복

- `book/01-toxin/1-2-contour.md:13-15` · **PASS**
- 확인: 근육 안 주사 → 선택적 마비 → 위축을 한 문장으로 합쳤고, 다음 줄은 시술 목적·표적 근육을 설명해 중복이 아니다.
- 근거: [BOTOX Prescribing Information · DailyMed](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33d066a9-34ff-4a1a-b38b-d10983df3300); Fedorowicz et al., PMID 24018587(초록만 확인).
- 남은 방향: 없음.

## 회귀·기타 검수

- 비교표(R12): `1-compare.md:9-15`의 7개 행은 각 항의 원리·층·적응증·설계·단위·효과·부작용·병용 내용을 현재 본문과 일치하게 요약한다. 발바닥과 큐레이션의 제한도 반영됐다.
- 빠진 중요 금기·심각한 부작용(R05): 1차 PASS를 유지한다. BOTOX·XEOMIN 허가사항의 원거리 확산, 삼킴·호흡 위험, 과민증, 주사 부위 감염, 신경근접합부 장애, 상호작용과 임신·수유 주의가 `1-0-drug.md` 및 참조 항에 유지됐다.
- 항 나눔(R10·R15): 같은 A형 톡신을 놓는 곳에 따라 약·주름·윤곽·스킨·다한증·침샘·큐레이션으로 나눈 구조는 D4와 baseline에 맞는다. 큐레이션은 별도 원리가 확인된 항으로 단정하지 않는다.
- 어투·개조식(R06·R07): 기계 검사 실패 0이며 본문 의문문·광고 문구 0이다. 사실 줄은 개조식 평서로 유지됐다.
- 그림(R03·R08): 수정 대상 `1-5-salivary-glands.svg`는 본문·REQUESTS·Hu 원문과 일치한다. 나머지 5개 SVG는 1차에서 PASS했고 이번 수정으로 참조 파일명·요청 근거의 회귀가 없다.
- `〔확인 필요〕`(R09): 큐레이션 구성은 baseline이 병원 확인 대상으로 명시했고 공개 근거로 닫을 수 없다. 허벅지 윤곽, 미용 침샘 지속, 스킨 톡신 농도·주기 등도 이번 재검수에서 새 공개 근거로 닫지 못했으며 현재 표기가 맞다.

## 완료 조건 판정

- 1단계 기계 검사: **PASS**(실패 0).
- 2단계 내용 검수: **PASS**(FAIL 0건, WARN 1묶음).
- 남은 조치: 필수 수정 없음. 고유 출처 9개의 초록 확인은 원문 확보 시 순차 해소한다.
