# 02-ha 장 검수

- 검수일: 2026-12-03
- 대상: `book/02-ha/` 전체
- 최종 판정: **FAIL**
- 사유: FAIL 지적 6건(R03 1 · R05 3 · R08 1 · R12 1)이 있다.

## 1. 기계 검사

- 명령: `uv run scripts/check.py book/02-ha`
- 결과: 종료 코드 0 · 출력 0줄 · 기계 검사 PASS.

## 2. 출처 대조 범위

- 모든 항의 본문, 비교표 2개, 그림 3개, `img/REQUESTS.md`, 장 머리를 읽었다.
- 출처를 실제로 연 대조는 우선순위 칸(① 원리 · ② 닿는 층 · ⑤ 양의 단위 · ⑥ 효과 · ⑦ 부작용·금기)의 단정 문장 **148/253줄(58.5%)**이다. 아래 수치는 확인 필요 줄을 제외한 우선순위 단정 문장을 분모로 삼았다.

| 항 | 실제 출처 대조 / 우선 대조 대상 |
|---|---:|
| 2-1-1 쥬비덤 | 22/33 |
| 2-1-2 레스틸렌(아이라이트) | 20/31 |
| 2-1-3 벨로테로 | 18/34 |
| 2-1-4 셀레스텔라 | 2/2 |
| 2-1-5 에피티크 | 15/24 |
| 2-2-1 스킨바이브 | 24/31 |
| 2-2-2 벨로테로 리바이브 | 15/28 |
| 2-2-3 하이주 | 13/13 |
| 2-2-4 릴리이드M | 0/3 |
| 2-2-5 힐로웨이브 | 0/13 |
| 2-3-1 히알라제 | 19/41 |

- 직접 연 주요 원문: AbbVie JUVÉDERM VOLUMA XC/SKINVIVE DFU, Galderma Restylane Eyelight/Restylane IFU, Merz BELOTERO Balance 한국·영국 IFU 및 Revive 호주 IFU, Jetema e.p.t.q. 공식 페이지·eve S IFU, FDA SSED/labeling, 식약처 의약품안전나라 하이주·메디톡스히알라제주 상세, PMC 논문 원문, 명동점 매핑 JSON.
- 식약처 의료기기 전자민원창구 각주들은 모두 검색 첫 화면 `https://emedi.mfds.go.kr/search/data/MNU20237`만 가리켜 품목별 첨부문서를 자동 재현하지 못했다. 따라서 릴리이드M·힐로웨이브는 인용된 허가번호와 본문 사이를 독립 대조하지 못했고, 이 사실을 미대조 수치에 반영했다.

## 3. FAIL 지적

### F01

- `book/02-ha/img/2-3-1-enzyme.svg:35` · **FAIL · R08**
- 무엇: 보라색 세로선을 `가교 결합`으로 표시한 뒤 효소 화살표(`:53`)가 바로 그 세로선에 닿는다. 그림은 히알루로니다제가 BDDE 가교 결합 자체를 자르는 것처럼 가르치지만, 본문 `2-3-1-hyalase.md:13`과 근거는 HA 주사슬의 N-아세틸글루코사민-글루쿠론산 사이 글루코사미니드 결합을 가수분해한다고 설명한다. 가교는 효소의 접근을 어렵게 하는 요소이지 효소 화살표가 직접 가리킬 절단점이 아니다.
- 근거: AMPHADASE Prescribing Information, DailyMed, `https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8396ea96-7cb5-4e26-87a4-90bca9c3c6dd`; `2-3-1-hyalase.md:12-19`.
- 고칠 방향: 효소 화살표를 파란 HA 주사슬의 결합점으로 옮기고 그 지점에서 파란 사슬이 끊어진 모습을 그린다. 보라 가교는 그대로 남기거나 효소 접근을 막는 장애물로만 표현한다.

### F02

- `book/02-ha/2-2-3-hiju.md:64` · **FAIL · R05**
- 무엇: 금기 칸에 허가사항의 유일한 정식 금기인 `이 약의 성분에 대해 과민증 병력이 있는 환자`가 빠졌다. 반면 `혈관 내 투여 금지`와 `안과용 사용 금지`는 허가문서의 `적용상의 주의`인데 금기로 옮겨졌다. 같은 허가문서의 피부질환·감염 환자 주의와 관절 통증·종창·수종·발적·열감 등 실제 이상반응도 빠져 있고 흔한 부작용 칸은 확인 필요로만 남았다.
- 근거: 식약처 의약품안전나라 하이주(히알루론산나트륨)(프리필드), `https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200907174` · 사용상의주의사항 1, 2, 3, 5항.
- 고칠 방향: 허가상 금기·주의·이상반응을 정확히 분리해 넣고, 피부 주입은 허가 밖이라는 문맥을 각 줄에 유지한다.

### F03

- `book/02-ha/2-1-2-restylane.md:88` · **FAIL · R05**
- 무엇: Eyelight IFU의 중요한 경고인 활성 염증/감염 부위 시술 연기와 임신·수유 중 안전성 미확립이 ⑦에 없다. 본문은 알레르기·출혈·헤르페스만 담아 안전성 경고가 불완전하다.
- 근거: Restylane Eyelight eIFU USA, `https://www.galderma.com/us/sites/default/files/2023-05/Restylane_Eyelight_eIFU_USA.pdf` · Warnings/Precautions(활성 염증·감염 부위 연기, 임신·수유 안전성 미확립).
- 고칠 방향: ⑦ 금기/주의에 두 경고를 추가하고, `금기`와 `안전성 미확립/시술 연기`를 같은 강도로 쓰지 않도록 구분한다.

### F04

- `book/02-ha/2-2-2-belotero-revive.md:72` · **FAIL · R05**
- 무엇: 호주 IFU의 핵심 금기인 혈관 내 주입 금지와 활성 피부 염증·감염 부위 주입 금지가 빠졌다. `:70`에 혈관 합병증 결과만 적는 것은 금지 행동 자체를 대체하지 못한다.
- 근거: BELOTERO Revive Instructions for Use (AU 2023-09-22), `https://www.ifu.merzaesthetics.com/products/download/53024/Belotero®-Revive-AU-V01-22-SEP-2023.pdf` · §6 Contra-indications.
- 고칠 방향: 두 금기를 ⑦에 명시하고 기존 혈관 합병증 줄과 중복되지 않게 원인(혈관 주입 금지)과 결과(실명·뇌허혈 등)를 나눈다.

### F05

- `book/02-ha/2-1-3-belotero.md:21` · **FAIL · R03**
- 무엇: `표피(superficial)`라고 써서 필러를 표피에 주입한다고 읽힌다. 한국 IFU 자체에 `표피(superficial)`이라는 오역성 문구가 있지만 같은 제품의 영국 IFU는 `superficial to mid-dermis`, 즉 얕은 진피~진피 중간이라고 명시한다. 비전공 독자에게 표피와 진피는 완전히 다른 층이므로 원문 오역을 그대로 교과서 층 이름으로 확정하면 안 된다.
- 근거: BELOTERO Balance Lidocaine 한국 IFU, `https://www.ifu.merzaesthetics.com/products/download/53871/Belotero®-Balance%20Lidocaine-KR-V01-01-OCT-2024.pdf`; 영국 IFU, `https://www.ifu.merzaesthetics.com/products/download/53595/Belotero®-Balance%20Lidocaine-GB-V02-10-Mar-2025.pdf` · indication/injection technique의 `superficial to mid-dermis`.
- 고칠 방향: `한국 설명서에는 표피(superficial)라고 적혔으나 영문 IFU상 얕은 진피~진피 중간`으로 출처 충돌을 밝히거나, 정확한 해부학 용어 `진피 얕은 층~진피 중간`을 본문·표에 쓴다.

### F06

- `book/02-ha/2-1-compare.md:9` · **FAIL · R12**
- 무엇: 비교표는 쥬비덤 라인업 농도를 `15~24 mg/mL`로 요약하지만 항 본문 `2-1-1-juvederm.md:59`에는 볼럭스 25 mg/mL가 포함된다. 비교표와 항 본문이 수치상 불일치한다.
- 근거: JUVÉDERM VOLUX XC DFU, `https://www.rxabbvie.com/pdf/juvederm-volux-xc_dfu.pdf`; FDA SSED P110033/S065, `https://www.accessdata.fda.gov/cdrh_docs/pdf11/P110033S065B.pdf` · HA 25 mg/mL, lidocaine 0.3% w/w.
- 고칠 방향: 볼럭스를 라인업에 포함할 경우 `15~25 mg/mL`로 고치고, 제외할 경우 비교표 범위가 어떤 제품만 뜻하는지 명시한다.

## 4. WARN 지적

### W01

- `book/02-ha/2-2-5-hilowave.md:15` · **WARN · R10/R15**
- 무엇: 본문 스스로 HILOWAVE가 가교 HA를 피하지방에 넣어 부피를 늘리는 볼륨 필러형이라 `2-2 수분 부스터(약가교·비가교)`와 원리가 맞지 않을 수 있다고 적었다. 코디 판단으로 넘겼으므로 즉시 FAIL은 아니지만, 절 분류를 확정하기 전에는 2-2 비교표의 동질성이 깨진다.
- 근거: 본문이 인용한 식약처 제허14-1193호 HILOWAVE 품목정보/첨부문서, 검색 진입점 `https://emedi.mfds.go.kr/search/data/MNU20237`(품목별 첨부문서는 독립 재현 못함).
- 고칠 방향: 명동점 제품 동일성을 먼저 확인하고, 동일 제품이면 2-1 이동 또는 2-2 절 정의 변경을 코디가 결정한다.

### W02

- `book/02-ha/2-1-1-juvederm.md:59` · **WARN · R09**
- 무엇: 볼럭스 리도카인 함량·허가 쓰임은 공개 FDA/제조사 공식 문서로 닫을 수 있는데 확인 필요로 남았다.
- 근거: JUVÉDERM VOLUX XC DFU, `https://www.rxabbvie.com/pdf/juvederm-volux-xc_dfu.pdf` · 25 mg/mL HA, lidocaine 0.3% w/w, 21세 이상 중등도~고도 턱선 윤곽 소실의 턱선 개선, 피하/골막 위 주입.
- 고칠 방향: 해당 두 칸을 공식 DFU 내용으로 닫는다.

### W03

- `book/02-ha/2-1-2-restylane.md:48` · **WARN · R09**
- 무엇: 리도카인 없는 Restylane의 미국 허가 쓰임은 이미 공개 공식 IFU에 있는데 확인 필요로 남았다.
- 근거: Restylane US IFU, `https://www.galderma.com/us/sites/default/files/2020-09/90-34704-03%20Restylane%20eIFU.pdf` · 진피 중간~깊은 층의 중등도~고도 얼굴 주름·접힘(팔자 주름 등), 21세 이상 입술 증대.
- 고칠 방향: 표의 허가 쓰임을 공식 IFU로 닫는다.

### W04

- `book/02-ha/2-1-4-celestella.md:12` · **WARN · R02**
- 무엇: 유일한 제품 근거 URL은 TLS 인증서가 만료되어 정상 검증 연결로 열리지 않았고, 인증 검증을 끈 뒤에야 `HA 필러·10실린지` 문구를 확인했다. 제조사·허가번호·사용설명서가 없는 유통사 전시회 소식만으로는 제품 안전성 항을 검수할 수 없다.
- 근거: 한청메디컬 2026 KIMES 게시물, `https://hanchungmedical.com/KIMES2026`; 자사 제품 목록 `https://hanchungmedical.com/HanchungProduct`에는 셀레스텔라가 없음.
- 고칠 방향: 안정적으로 열리는 제조사/식약처 허가 문서를 확보하기 전까지 현재 확인 필요 표기를 유지하고, 유통사 게시물을 핵심 제품 사양의 단독 근거로 확대하지 않는다.

### W05

- `book/02-ha/2-3-1-hyalase.md:71` · **WARN · R02**
- 무엇: Cohen 합의 권고 각주는 `(초록만 확인)`으로 표시되어 있고 원문은 대조하지 못했다. SPEC 지시대로 WARN이다.
- 근거: PubMed abstract, `https://pubmed.ncbi.nlm.nih.gov/25964629/`.
- 고칠 방향: 문장은 유지할 수 있으나 원문 확보 전까지 초록 한계 표기를 유지한다.

### W06

- `book/02-ha/2-2-1-skinvive.md:41` · **WARN · R06**
- 무엇: `리도카인 0.3% w/w 다.`는 교과서 평서 문장으로 어색하다.
- 근거: 문체 규칙 SPEC §6.
- 고칠 방향: `리도카인은 0.3% w/w이다.`처럼 고친다.

## 5. PASS 확인

- **R01/R04:** 실제 대조한 148개 우선 문장 가운데 위 지적 외 핵심 수치·단위는 원문과 일치했다. 예: Skinvive 0.01~0.05 mL, 0.5~1 cm, 뺨 4.0 mL·목 3.0 mL; Eyelight 3/6/9/12개월 반응률; 하이주 10 mg/mL·2 mL·주 1회 3주; 메디톡스히알라제주 1,500 IU.
- **R06/R07:** 의문문·광고 어투는 없고 개조식 구조를 지켰다. W06 외 문체상 장을 막는 결함은 찾지 못했다.
- **R08:** `2-1-1-layers.svg`, `2-2-1-microdepot.svg`는 본문·요청의 층, 깊이, 방향, 수치, 한국어 글자와 일치했다. `2-3-1-enzyme.svg`만 F01이다.
- **R12:** 비교표 2개의 행과 항 구성은 맞고, F06 외 확인한 요약은 본문과 일치했다.
- **R13/R14:** 가격·이벤트·광고성 범위 이탈은 없고 허가 적응증과 그 밖의 쓰임을 구분했다.
- **R15:** 제품별 항 분리는 대체로 성분·설계 차이를 따른다. 다만 힐로웨이브는 W01의 코디 결정이 남았다.
- **R16:** `title`은 baseline 토큰과 일치하고, 명동점 매핑 `myeongdong-mapping-20261120-v3.json` 대조 결과 각 항의 `hub`는 PRC-100/111/130 배정과 일치했다.
- `img/REQUESTS.md` 3건은 본문 파일명·캡션·근거 키와 맞고 실제 SVG 3개가 존재한다.

## 6. 완료 조건 판정

- 1단계 기계 검사: PASS.
- 2단계 codex 검수: **FAIL**(FAIL 6 · WARN 6).
- F01~F06 수정 뒤 기계 검사부터 다시 실행해야 한다.
