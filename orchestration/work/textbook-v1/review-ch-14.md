# 14 장 「손 기법」 검수

- 검수일: 2026-12-03
- 판정: **FAIL**
- 기계 검사: `uv run scripts/check.py book/14-manual` **실패 0**(출력 없음, exit 0)
- 완료 조건: SPEC-001 §10의 2 단계(codex 검수 FAIL 0)를 충족하지 못했다.

## 검수 범위 · 출처 대조

- `index.md`, 3 개 항 파일, `14-compare.md`, `img/REQUESTS.md`를 모두 읽었다.
- 항 본문의 사실 줄 152 개 중 139 개를 출처와 대조했다: 14-1은 41/45, 14-2는 43/44, 14-3은 55/63이다. 원리 · 층 · 단위 · 효과 · 부작용 · 금기의 수치와 단정문을 우선했다.
- 실제로 연 주요 원문은 식품의약품안전처 허가사항(197500023), DailyMed KENALOG-10 PI, NICE NG198 · 2026 surveillance decision, DermNet, FDA K192185 510(k) Summary, IADVL 지침, PMC 원문, PubMed 초록이다.
- PubMed 문서는 장에 든 PMID 목록을 일괄 열어 서지 · 초록을 확인했다. 본문이 `(초록만 확인)`으로 표시한 서로 다른 출처 21 개는 아래 W01로 남긴다.
- `clinic_chat/data/kos/myeongdong-mapping-20261120-v3.json`은 작업 트리와 `/Users/kknaks` 아래에서 찾지 못했다. 따라서 `hub`, 진료항목 배정, 명동점 단위 줄은 원장 대조가 불가했다(F05).

## FAIL

### F01 — 허가사항의 중대한 이상반응 누락

- `book/14-manual/14-2-acne-injection.md:72` · **FAIL** · R05 · 근거: [트리암시놀론주사40밀리그램 국내 허가사항](https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=197500023) 「4. 이상반응」 11), 12)(3) · 무엇: 얼굴의 염증주사에 직접 중요한 `쇼크 · 아나필락시스모양 반응`과 `두경부 투여 뒤 망막동맥 폐쇄로 인한 실명 · 시력장애`가 「드물지만 심각한 부작용」에 없다. · 고칠 방향: 두 항목을 국내 허가사항의 조건과 함께 14-2 ⑦에 추가하고 비교표에도 핵심 위험을 반영한다.

### F02 — 국내 허가사항 금기 · 국소 감염 경고 누락

- `book/14-manual/14-2-acne-injection.md:78-83` · **FAIL** · R05 · 근거: [트리암시놀론주사40밀리그램 국내 허가사항](https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=197500023) 「2. 다음 환자에는 투여하지 말 것」, [KENALOG-10 PI](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ec04ecbb-2896-3feb-85fd-a64aba93b289) `Immunosuppression and Increased Risk of Infection` · 무엇: 국내 허가사항의 `유효한 항균제가 없는 감염증 · 전신 진균 감염증`, `자연발생적 혈소판감소증 · 자반병`, `단순포진 · 대상포진 · 수두` 금기가 빠졌다. 미국 PI는 급성 국소 감염이 있는 곳에 병변 내 투여하지 말라고 한다. · 고칠 방향: 제품 허가사항의 금기를 ⑦에 빠짐없이 복구하고, 여드름 병변 내 주사에 해당하는 국소 감염 금기를 분명히 적는다.

### F03 — 서브시전과 설계가 다른 Cellfina를 한 항에 혼합

- `book/14-manual/14-3-subcision.md:40,68` · **FAIL** · R15 · 근거: [FDA 510(k) K192185 The Cellfina System](https://www.accessdata.fda.gov/cdrh_docs/pdf19/K192185.pdf) pp. 2-3 · 무엇: 14-3의 나머지는 여드름 흉터에 바늘 · 캐뉼라를 손으로 움직이는 서브시전이다. Cellfina는 성인 여성의 엉덩이 · 허벅지 셀룰라이트를 위해 `멸균 1회용 키트 + 전기기계식 50회용 모터 모듈`로 피하조직을 정밀하게 박리하는 별도 기기다. 이 기기의 5년 효과를 수기 서브시전의 지속성 줄과 섞으면 독자가 같은 설계 · 근거로 오해한다. · 고칠 방향: 현 목차의 14-3에서 Cellfina 줄을 빼거나, 진료 범위에 실제 Cellfina가 있다면 D4에 따라 설계 · 기기 · 허가 적응증을 채우는 독립 항으로 나눈다.

### F04 — ②에 0-1 열두 이름 밖 층 · 구조 이름 사용

- `book/14-manual/14-1-extraction.md:24` · **FAIL** · R03 · 근거: SPEC-001 §4 ②, D13-③(허용 이름 `표피 · 진피 · 피하지방 · SMAS · 근육 · 땀샘 · 피지샘 · 모낭 · 혈관 · 신경 · 침샘 · 골막`) · 무엇: `피지샘 관`은 허용 목록에 없다. · 고칠 방향: ②에서는 `모낭 · 피지샘`만 써서 자리를 설명하고, 관의 병리는 ①에 둔다.
- `book/14-manual/14-2-acne-injection.md:24-25` · **FAIL** · R03 · 근거: 같은 SPEC 규정 · 무엇: `피하`는 허용된 층 이름 `피하지방`이 아니다. · 고칠 방향: 설문지의 원문 카테고리를 풀어쓰되 ②의 층 표기는 `피하지방`으로 통일한다.
- `book/14-manual/14-compare.md:9-10` · **FAIL** · R03 · 근거: 같은 SPEC 규정 · 무엇: 비교표 ②에도 `피지샘 관`, `피하로`가 반복된다. · 고칠 방향: 본문을 고친 뒤 비교표를 같이 맞춘다.

### F05 — 명동점 매핑 원장을 열 수 없어 R02 · R16 미검증

- `book/14-manual/index.md:25-35` · **FAIL** · R02, R16 · 근거: SPEC-001 §3.4, §5.2, §9 R02 · R16; 각 항의 `[^kos]` 정의와 front matter `hub` · 무엇: 각주가 가리키는 `clinic_chat/data/kos/myeongdong-mapping-20261120-v3.json`이 작업 트리에도, 현재 접근 가능한 `/Users/kknaks` 아래에도 없다. `PRC-558/556/555` 합집합, 진료항목 배정 5행, 명동점 단위와 제품명 확인 필요 줄을 대조할 수 없다. · 고칠 방향: 검수 환경에서 열리는 안정적인 경로로 스냅샷을 제공한 뒤 `hub` · 배정 · 단위를 재검수한다.

## WARN

### W01 — 초록만 확인한 출처 21 개

- `book/14-manual/14-1-extraction.md:99-116`, `book/14-manual/14-2-acne-injection.md:102-106,111`, `book/14-manual/14-3-subcision.md:117,121,123-129` · **WARN** · R02 · 근거: 각 각주의 PubMed 서지 · 초록, SPEC-001 §3.4 · 무엇: `(초록만 확인)` 표시는 정확하지만 SPEC이 검수 WARN으로 지정한다. 비교표와 index의 재사용 각주는 같은 문서이므로 중복 수에서 빼고 21 개다. · 고칠 방향: 수치 · 시술 순서 · 병용 시점을 담은 줄은 가능하면 PMC 원문이나 저널 원문으로 승격한다.

### W02 — 빈도 근거 없이 ‘흔한’ · ‘드물지만’으로 묶은 부작용

- `book/14-manual/14-2-acne-injection.md:66-75` · **WARN** · R05 · 근거: [KENALOG-10 PI](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ec04ecbb-2896-3feb-85fd-a64aba93b289), [DermNet Intralesional steroid injection](https://dermnetnz.org/topics/intralesional-steroid-injection), Gallagher et al. PMID 33488919 · 무엇: DermNet은 국소 지방위축을 지연성 국소 부작용 중 `most common`으로 적지만, 허가사항의 긴 피부 이상반응 목록 전체의 빈도는 제시하지 않는다. 설문은 부작용으로 다시 내원한 환자를 물었을 뿐 실제 발생률을 추정한 시험이 아니다. · 고칠 방향: 빈도가 확인된 것만 흔한/드문 구조에 배치하고, 확인되지 않은 항목은 빈도를 단정하지 않는다.
- `book/14-manual/14-3-subcision.md:81-86` · **WARN** · R05 · 근거: [DermNet Subcision](https://dermnetnz.org/topics/subcision), Sun & Lim PMID 39492124/PMC11743319 · 무엇: DermNet의 비후성 흉터 수치는 5~10%이고, 해당 문서는 이를 `드물다`고 분류하지 않는다. Sun 리뷰는 최근 문헌에서 비후성 흉터가 거의 보고되지 않는다고 하여 출처간 빈도 표현도 다르다. · 고칠 방향: 수치 출처와 최근 리뷰의 조건을 분리해 적고 `드물지만`을 일괄 표제로 쓰지 않는다.

### W03 — 비교표가 염증주사의 핵심 안전 정보를 누락

- `book/14-manual/14-compare.md:10` · **WARN** · R12 · 근거: 국내 트리암시놀론 허가사항, 위 F01 · F02 · 무엇: ⑦ 요약이 `피부 · 피하 위축 · 색소 변화 · 과민반응 금기`에 멈춰 실명 위험과 중요 감염 · 자반병 금기를 빼먹는다. · 고칠 방향: F01 · F02를 복구한 뒤 상담에서 중요한 심각 부작용 1 개와 금기 묶음을 요약한다.

### W04 — 14-1 그림 요청의 근거 각주가 표시 내용보다 좁음

- `book/14-manual/img/REQUESTS.md:3-8` · **WARN** · R08 · 근거: Khunger & IADVL Task Force, `Standard guidelines of care for acne surgery`, PMID 18688101/[IJDVL 원문](https://ijdvl.com/standard-guidelines-of-care-for-acne-surgery/) · 무엇: `#khunger08`은 압출기로 막힌 피지모낭의 `contents`를 밀어내는 방법은 지지하지만, 그림 속의 구체 라벨 `각질 · 피지 마개`까지는 그 출처에 없다. 본문의 다른 출처는 마개 성분을 설명한다. · 고칠 방향: 요청의 라벨을 `모낭 내용물`로 좁히거나, 손기법과 내용물 조성을 함께 지지하는 각주로 교체한다.

### W05 — 그림 실물 미제작으로 R08 완전 판정 보류

- `book/14-manual/14-1-extraction.md:18`, `book/14-manual/14-2-acne-injection.md:17`, `book/14-manual/14-3-subcision.md:19` · **WARN** · R08 · 근거: SPEC-001 §7, §10 · 무엇: 본문은 SVG 3 개를 참조하지만 `img/`에는 `REQUESTS.md`만 있다. 요청의 층 · 화살표 · 한국어 글자는 본문과 대체로 맞지만 실제 그림의 깊이 · 방향 · 라벨은 판정할 수 없다. · 고칠 방향: 그림 제작 뒤 R08로 재검수한다. 14-2는 특히 바늘 끝이 `진피` 안에 있는지와 오류 예시가 `피하지방` 위축으로 표시됐는지를 본다.

## PASS 항목

- **PASS · R06/R07**: 의문문 · 2인칭 · 권유 · 광고 어투는 발견하지 못했고, 본문은 개조식 평서문을 지켰다.
- **PASS · R10/R15(나머지)**: 압출 · 트리암시놀론 병변 내 주사 · 바늘 서브시전을 나눈 것은 서로 다른 작용 방식이므로 타당하다. Cellfina 혼합만 F03으로 예외다.
- **PASS · R09**: 본문의 `〔확인 필요〕` 9 줄에 사실을 섞은 것은 없다. 검색한 공개 출처로 즉시 닫을 수 있는 것도 발견하지 못했다. 14-1의 2주 간격은 시험 설계일 뿐 표준 재시술 주기로 단정할 수 없고, 14-2의 국내 · 미국 허가 재투여 간격은 여드름 전용 지속기간이 아니다.
- **PASS · R12(사실 일치)**: F03 · F04 · W03 외의 비교표 요약은 각 항 본문과 수치 · 조건이 일치한다.
- **PASS · R13**: 가격 · 이벤트 · 범위 밖 시술은 발견하지 못했다. Cellfina는 범위 밖 상품 확장보다 항 단위 혼합 문제로 F03에 분류했다.

## 재검수 순서

1. F01 · F02의 허가사항 중대 안전 정보를 14-2 ⑦과 비교표에 복구한다.
2. F03의 Cellfina 두 줄을 14-3에서 제거하거나 독립 항으로 분리한다.
3. F04의 ② 이름을 열두 표준 이름으로 통일한다.
4. KOS 매핑 스냅샷을 열 수 있게 한 뒤 R16을 다시 판정한다.
5. `uv run scripts/check.py book/14-manual` 실패 0 → 출처 재대조 → 그림 제작 뒤 R08 순으로 재검수한다.
