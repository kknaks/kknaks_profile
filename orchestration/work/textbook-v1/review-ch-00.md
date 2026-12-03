# 00-basics 장 검수

- 검수일: 2026-12-03
- 최종 판정: **FAIL**
- 기계 검사: `uv run scripts/check.py book/00-basics` 종료 코드 0, 실패 0.
- 내용 줄 대조: 각주가 붙은 사실 줄 176줄 중 123줄은 FDA 원문 PDF · PMC 원문 · PubMed 초록을 실제로 열어 대조했다. 나머지 53줄은 NCBI Bookshelf 15개 문서가 이 환경에서 reCAPTCHA로 막혀 원문을 직접 열지 못했다. 검색 색인으로 일부를 보조 대조했지만 아래에서 별도로 제한을 적었다.
- 출처 URL: 장 전체의 고유 URL 55개를 모두 열어 보았다. FDA PDF 7개, PMC 원문 18개, PubMed 초록 14개는 열렸고, PMC 1개(`PMC5801452`)는 원문 URL 대신 검색 색인만 열렸으며, NCBI Bookshelf 15개는 직접 열리지 않았다.
- 범위: `index.md`, 기초 파일 4개, `img/REQUESTS.md`를 검수했다. 0장은 제품 · 시술 항의 8칸 구조가 아니므로 빠진 허가 금기 · 부작용(R05), 항 나눔(R15), 비교표(R12)는 해당 없음이다.

## FAIL

### F01 · 피하지방이 비타민 D를 생성한다는 인과가 출처와 다름

- `book/00-basics/0-1-skin-layers.md:42` · **FAIL · R01**
- 무엇: 문장은 피하지방의 지방조직이 지질 저장과 비타민 D 생성에 중요하다고 묶는다. 인용한 StatPearls는 피하조직의 기능으로 지방 저장 · 완충 · 보온 · 아래 구조 연결을 설명하고, 비타민 D 합성은 피하 지방조직이 아니라 피부/외피계의 기능으로 설명한다. 비타민 D3의 광화학 합성은 표피에서 일어난다는 NCBI 자료도 확인된다.
- 근거: [Physiology, Integument · StatPearls](https://www.ncbi.nlm.nih.gov/books/NBK554386/) · [Overview of Vitamin D · NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK56061/)
- 고칠 방향: 지질 저장 · 완충 · 보온만 피하지방 기능으로 남기고, 비타민 D 합성은 표피 설명으로 옮겨 별도 출처를 단다.

### F02 · 여드름 흉터 80~90% 수치가 인용 원문에 없음

- `book/00-basics/0-2-concerns.md:60` · **FAIL · R01 · R04**
- 무엇: 인용 원문은 위축 흉터와 비후성/켈로이드 흉터의 비를 `3:1`로 적고, 위축 흉터 중 아이스픽 60~70% · 박스카 20~30% · 롤링 15~25%를 제시한다. `여드름 흉터가 있는 사람의 80~90%는 위축 흉터`라는 문장과 수치는 이 출처에 없다.
- 근거: [Acne Scars: Pathogenesis, Classification and Treatment · Dermatology Research and Practice 2010](https://pmc.ncbi.nlm.nih.gov/articles/PMC2958495/)
- 고칠 방향: 이 출처만 유지한다면 3:1로 고치거나, 80~90%를 직접 보고하는 원문을 새로 달고 모집단과 분모를 그대로 적는다.

### F03 · 네 깊이를 모두 ‘같은 약’의 차이로 묶음

- `book/00-basics/0-3-injection-planes.md:11` · **FAIL · R01**
- 무엇: 문장은 같은 약을 진피 · 피하지방 · 근육 · 골막 위 중 어디에 놓느냐에 따라 작용 대상이 달라진다고 단정한다. 그러나 각주는 서로 다른 제품을 합친 것이다. BOTOX는 근육 안/진피 안, KYBELLA는 피하지방, JUVÉDERM VOLUMA XC는 피하/골막 위 투여를 각각 뒷받침할 뿐, 한 약이 네 깊이에 쓰인다는 근거가 아니다.
- 근거: [BOTOX Cosmetic Prescribing Information · US FDA](https://www.accessdata.fda.gov/drugsatfda_docs/label/2018/103000s5306lbl.pdf) · [BOTOX Prescribing Information · US FDA](https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/103000s5309lbl.pdf) · [KYBELLA Prescribing Information · US FDA](https://www.accessdata.fda.gov/drugsatfda_docs/label/2015/206333s000lbl.pdf) · [JUVÉDERM VOLUMA XC SSED · US FDA](https://www.accessdata.fda.gov/cdrh_docs/pdf11/P110033B.pdf)
- 고칠 방향: `약과 시술에 따라 목표 깊이와 작용 대상이 달라진다`로 고치거나, 같은 약의 깊이 차이를 설명하려면 실제로 같은 약을 비교한 근거만 사용한다.

### F04 · 골막 높이에 큰 혈관이 없다는 안전성 단정이 출처보다 넓음

- `book/00-basics/0-3-injection-planes.md:50` · **FAIL · R01**
- 무엇: 인용 리뷰는 골막 높이에 큰 혈관이 없다고 보고하지 않는다. 눈물고랑/안와주름 부위의 골막 주사는 각동맥 손상 위험이 이론적으로 낮다고 제한해 말하면서도, 비구순 부위의 각동맥과 안와하공에서 나오는 안와하동맥 등 위험 구역을 함께 설명한다. 현재 문장은 부위 조건을 빼고 혈관이 없다고 바꿔 안전성을 과장한다.
- 근거: [Optimizing Infraorbital Hollows Treatment With Hyaluronic Acid Fillers · Aesthetic Surgery Journal Open Forum 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12460893/)
- 고칠 방향: `눈물고랑의 특정 골막 주사 지점에서 각동맥 손상 위험이 이론적으로 낮다`처럼 부위와 혈관을 한정하고, 안와하공 · 비구순 위험 구역을 같은 줄 또는 바로 다음 줄에 함께 적는다. `큰 혈관이 없다`는 표현은 삭제한다.

### F05 · 0-1 그림 요청의 단일 근거가 요청 범위를 뒷받침하지 못함

- `book/00-basics/img/REQUESTS.md:3` · **FAIL · R08**
- 무엇: 요청은 땀샘 · 피지샘 · 모낭 · 혈관 · 신경 · 침샘까지 그리게 하지만 `:8`의 근거는 SMAS 문서 하나뿐이다. 이 문서는 얼굴 층과 SMAS를 설명하지만 요청한 피부 부속 구조 전체의 위치 근거가 아니다. SPEC §7은 그림이 담는 사실이 요청의 근거 출처 범위 안에 있어야 한다.
- 근거: [Anatomy, Skin, Superficial Musculoaponeurotic System (SMAS) Fascia · StatPearls](https://www.ncbi.nlm.nih.gov/books/NBK519014/) · SPEC-001 §7 그림 규칙
- 고칠 방향: 본문 `0-1`의 부속 구조별 각주까지 포함하는 합성 근거 줄을 만들고 요청이 그 줄을 가리키게 하거나, 그림을 층 그림과 부속 구조 그림으로 나눈다.

### F06 · 0-3 그림 요청의 단일 근거가 네 주사 깊이 중 둘만 뒷받침함

- `book/00-basics/img/REQUESTS.md:12` · **FAIL · R08**
- 무엇: 요청은 진피 얕게 여러 점 · 피하 · 근육 안 · 골막 위 네 깊이를 그리지만 `:17`의 VOLUMA 근거는 피하와 골막 위만 뒷받침한다. 진피 주사와 근육 안 주사는 BOTOX/스킨부스터 자료가 필요하다.
- 근거: [JUVÉDERM VOLUMA XC SSED · US FDA](https://www.accessdata.fda.gov/cdrh_docs/pdf11/P110033B.pdf) · [BOTOX Cosmetic Prescribing Information · US FDA](https://www.accessdata.fda.gov/drugsatfda_docs/label/2018/103000s5306lbl.pdf) · [BOTOX Prescribing Information · US FDA](https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/103000s5309lbl.pdf) · SPEC-001 §7 그림 규칙
- 고칠 방향: 본문 그림 근거처럼 네 깊이를 각각 지지하는 복수 출처를 요청 근거에 연결하거나, 근거 하나가 각 그림 범위를 모두 덮도록 요청을 나눈다.

### F07 · 0-4 그림 요청의 단일 근거가 집속 초음파 부분만 뒷받침함

- `book/00-basics/img/REQUESTS.md:21` · **FAIL · R08**
- 무엇: 요청은 박피 레이저 · 프랙셔널 · 집속 초음파를 함께 그리지만 `:26`의 Marquardt 논문은 집속 초음파의 1.5 · 3.0 · 4.5 mm 표적만 뒷받침한다. 박피 레이저가 표피/얕은 진피를 없앤다는 내용과 프랙셔널 기둥 손상은 이 출처 범위 밖이다.
- 근거: [Microfocused Ultrasound With Visualization Induces Remodeling of Collagen and Elastin Within the Skin · Journal of Cosmetic Dermatology 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC11743342/) · [Fractional photothermolysis · PubMed](https://pubmed.ncbi.nlm.nih.gov/15216537/) · [Ablative Laser Resurfacing · StatPearls](https://www.ncbi.nlm.nih.gov/books/NBK557474/) · SPEC-001 §7 그림 규칙
- 고칠 방향: 세 방식의 복수 출처를 한 합성 근거 줄로 만들거나 세 그림으로 나누고, 각 요청이 자기 범위를 뒷받침하는 각주를 가리키게 한다.

## WARN

### W01 · 공개 출처로 닫을 수 있는 확인 필요 3건

- `book/00-basics/0-1-skin-layers.md:25` · **WARN · R09** · 얼굴 여섯 부위의 표피 · 진피 두께를 직접 측정한 공개 논문이 있다. 부위 · 성별 · 연령 조건을 보존해 수치를 넣을 수 있다. 근거: [Measurement of Epidermis, Dermis, and Total Skin Thicknesses from Six Different Face Regions](https://selcukmedj.org/pdf/measurement-of-epidermis-dermis-and-total-skin-thicknesses-from-six-different-face-regions-en-7154/)
- `book/00-basics/0-4-energy-tissue.md:42` · **WARN · R09** · 공개 리뷰는 콜라겐 변성 문턱을 약 60~65°C로 제시하며 시간 의존성을 함께 설명한다. 한 값으로 줄이지 말고 노출 시간 조건을 함께 적어 닫을 수 있다. 근거: [Neocollagenesis and Neoelastinogenesis: From the Laboratory to the Clinic](https://pmc.ncbi.nlm.nih.gov/articles/PMC5064677/)
- `book/00-basics/0-4-energy-tissue.md:64` · **WARN · R09** · 제조사 사양서에 PicoWay 핸드피스별 250~450 ps가 공개되어 있다. 기기 · 파장별 값으로 나눠 적으면 닫을 수 있다. 근거: [PicoWay system specifications · Candela](https://marketing.candelamedical.com/rs/620-HCU-218/images/PU07561EN_RevD_PicoWay-eBook-spread%20LR.pdf#page=31)
- `book/00-basics/0-3-injection-planes.md:53`은 얼굴 전체의 골막 위 혈관 안전성을 일반화할 근거가 없고 부위별 해부 위험이 달라 현재 확인 필요를 유지하는 편이 맞다.

### W02 · 초록만 확인 표시 19건

- `book/00-basics/index.md:34`; `book/00-basics/0-1-skin-layers.md:111,114`; `book/00-basics/0-2-concerns.md:81,82,86,87`; `book/00-basics/0-3-injection-planes.md:63,64,66,67,69`; `book/00-basics/0-4-energy-tissue.md:92,93,94,100,103,104,105` · **WARN · R02**
- 무엇: SPEC R02가 `(초록만 확인)` 각주를 WARN으로 규정한다. 수치 · 기법 · 해부 안전성 단정은 원문 확인 전까지 초록 범위를 넘기지 않아야 한다. 특히 `PMC5801452`와 StatPearls 문서는 공개 원문을 찾을 수 있으므로 원문 대조로 경고를 줄일 수 있다.
- 근거: 각 파일에 적힌 문서와 URL · SPEC-001 §9 R02.
- 고칠 방향: 공개 원문은 원문을 대조해 표시를 제거하고, 유료 원문은 초록에 실제로 있는 주장만 남긴다.

### W03 · NCBI Bookshelf 직접 열람 제한

- `book/00-basics/0-1-skin-layers.md:11-101` 중심 48줄, `book/00-basics/index.md:10` 1줄, `book/00-basics/0-4-energy-tissue.md:60,61,70,84` 4줄 · **WARN · R02**
- 무엇: NCBI Bookshelf 15개 URL이 이 검수 환경에서 reCAPTCHA로 막혀 53줄은 원문 본문을 직접 열지 못했다. 문서 번호와 검색 색인은 확인되었고, 색인으로 드러난 범위는 대조했으나 완전한 원문 대조는 아니다.
- 근거: 각 파일의 NCBI Bookshelf 각주 URL.
- 고칠 방향: 코디 또는 다음 검수에서 접근 가능한 네트워크/내보낸 PDF로 53줄을 다시 대조한다. 특히 층 · 부속 구조 위치를 우선 확인한다.

### W04 · 그림 실파일 없음

- `book/00-basics/0-1-skin-layers.md:9`; `book/00-basics/0-3-injection-planes.md:9`; `book/00-basics/0-4-energy-tissue.md:12` · **WARN · R08**
- 무엇: 본문에는 SVG 3개를 참조하지만 현재 `img/`에는 `REQUESTS.md`만 있고 SVG가 없어 실제 그림의 층 · 깊이 · 방향 · 한국어 글자를 검수할 수 없다.
- 근거: SPEC-001 §10은 그림이 그려진 뒤 R08 재검수를 요구한다.
- 고칠 방향: F05~F07의 근거 범위를 먼저 고친 뒤 그림을 만들고 R08을 다시 수행한다.

## PASS 항목

- R03: 직접 대조한 범위에서 본문이 정의한 핵심 층 이름(표피 · 진피 · 피하지방 · SMAS · 근육)과 주사/에너지 깊이의 명백한 층 오류는 찾지 못했다. 다만 W03의 53줄은 재대조가 필요하다.
- R06 · R07 · R13: 의문문 0, 광고 · 권유 어투 0, 문단형 본문 0, 제외 범위 · 가격 · 이벤트 0이다.
- R10 · R11 · R14 · R15 · R16: 0장 기초 파일 구조에 적용되는 범위에서 목차 이동, 칸 혼입, 적응증 갈래, 제품 항 나눔, hub/title 불일치는 없다. 제품 항 규칙은 대부분 해당 없음이다.
- R12: 0장은 기초 파일이고 비교표가 없는 구성이므로 해당 없음이다.
- 그림 요청의 파일 이름 · 본문 참조 · 요청 제목은 서로 일치하고, 그림 속 글자 목록은 한국어다. 다만 근거 범위는 F05~F07로 FAIL이다.

## 완료 조건 판정

- 1단계 기계 검사: PASS(실패 0).
- 2단계 내용 검수: **FAIL**(FAIL 7건, WARN 4묶음).
- 다음 조치: F01~F07 수정 후 `uv run scripts/check.py book/00-basics`부터 다시 실행하고, 그림 3개가 생성된 뒤 R08을 재검수해야 한다.
