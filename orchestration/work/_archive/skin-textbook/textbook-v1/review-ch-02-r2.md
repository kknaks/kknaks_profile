# 02 히알루론산 장 2차 검수

- 검수일: 2026-12-03
- 대상: `book/02-ha/` 전체와 1차 리포트 `review-ch-02.md`
- 최종 판정: **PASS (FAIL 0 · WARN 3)**
- 재검수 방식: 1차 FAIL 6건·WARN 6건을 항목별로 다시 보고, 수정된 문장 주변의 원문 적합성과 비교표·그림 회귀를 확인했다. 원고와 인박스에서 집필 워커의 별도 「이견」은 발견되지 않았다.

## 1. 기계 검사

- `uv run scripts/check.py book/02-ha`: **PASS (exit 0)**
- 무관한 기존 실패: 없음.

## 2. 1차 지적 재판정

| 1차 항목 | 2차 판정 | 확인 결과 |
|---|---|---|
| F01 · R08 | PASS | `book/02-ha/img/2-3-1-enzyme.svg:31-65`에서 효소 화살표 끝이 파란 주사슬의 끊어진 결합점에 닿고 보라색 가교선은 남아 있다. `2026-12-03 15:20:31 +0900` 수정본을 `/tmp/review-ch02-r2-enzyme.png`로 렌더해 겹침·잘림·화살표 방향까지 확인했다. 근거: AMPHADASE Prescribing Information, DailyMed, https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=8396ea96-7cb5-4e26-87a4-90bca9c3c6dd. |
| F02 · R05 | PASS | `book/02-ha/2-2-3-hiju.md:56-72`에 관절 투여 기준 부작용, 쇼크, 성분 과민증 금기, 신중 투여, 혈관·안과 적용상 주의, 임부·수유 주의가 서로 구분되어 들어갔다. 근거: 식약처 의약품안전나라 하이주 사용상의주의사항 1·2·3·5·6항, https://nedrug.mfds.go.kr/pbp/CCBBB01/getItemDetail?itemSeq=200907174. |
| F03 · R05 | PASS | `book/02-ha/2-1-2-restylane.md:90-98`에 활성 염증·감염 부위 시술 연기, 임신·수유·22세 미만 안전성 미확립, 혈관 내 주입 금지 경고가 추가되었다. 근거: Restylane Eyelight eIFU USA, Warnings/Precautions, https://www.galderma.com/us/sites/default/files/2023-05/Restylane_Eyelight_eIFU_USA.pdf. |
| F04 · R05 | PASS | `book/02-ha/2-2-2-belotero-revive.md:74-80`에 성분 과민증, 임신·수유, 감염·자가면역, 영구 필러 부위, 미간·코, 혈관 내 및 활성 염증·감염 부위 주입 금지가 반영되었다. 근거: BELOTERO Revive IFU (AU), §6 Contra-indications, https://www.ifu.merzaesthetics.com/products/download/53024/Belotero®-Revive-AU-V01-22-SEP-2023.pdf. |
| F05 · R03 | PASS | `book/02-ha/2-1-3-belotero.md:21-25`와 `:48-51`은 소프트·밸런스를 `진피 얕은 층~진피 중간`으로 고쳤고, 한국 IFU의 `표피(superficial)` 표기 충돌도 독자에게 명시했다. 근거: BELOTERO Balance Lidocaine GB IFU의 `superficial to mid-dermis`, https://www.ifu.merzaesthetics.com/products/download/53595/Belotero®-Balance%20Lidocaine-GB-V02-10-Mar-2025.pdf; 한국 IFU, https://www.ifu.merzaesthetics.com/products/download/53871/Belotero®-Balance%20Lidocaine-KR-V01-01-OCT-2024.pdf. |
| F06 · R12 | PASS | `book/02-ha/2-1-compare.md:9`의 쥬비덤 농도 범위가 `15~25 mg/mL`로 바뀌어 본문 `2-1-1-juvederm.md:57-62`의 볼럭스 25 mg/mL와 일치한다. 근거: JUVÉDERM VOLUX XC DFU, https://www.rxabbvie.com/pdf/juvederm-volux-xc_dfu.pdf. |
| W01 · R10/R15 | WARN 유지 | 힐로웨이브 제품 동일성과 절 분류 결정이 남아 있다. 아래 W01 참조. |
| W02 · R09 | PASS | `book/02-ha/2-1-1-juvederm.md:60`이 공식 VOLUX XC DFU로 25 mg/mL, 리도카인 0.3% w/w, 턱선 적응증을 닫았다. |
| W03 · R09 | PASS | `book/02-ha/2-1-2-restylane.md:48`이 공식 Restylane IFU로 얼굴 주름·접힘과 21세 이상 입술 적응증을 닫았다. 근거: https://www.galderma.com/us/sites/default/files/2020-09/90-34704-03%20Restylane%20eIFU.pdf. |
| W04 · R02 | WARN 유지 | 셀레스텔라의 안정적인 제조사·허가 근거가 여전히 없다. 아래 W04 참조. |
| W05 · R02 | WARN 유지 | Cohen 합의 권고는 여전히 초록만 확인한 출처다. 아래 W05 참조. |
| W06 · R06 | PASS | `book/02-ha/2-2-1-skinvive.md:41`이 `리도카인은 0.3% w/w 이다`로 고쳐져 평서 문장이 자연스럽다. |

## 3. 남은 WARN

### W01

- `book/02-ha/2-2-5-hilowave.md:12-20` · **WARN · R10/R15**
- 무엇: 원고가 인용한 HILOWAVE는 가교 HA를 피하에 주입해 부피를 늘리는 볼륨 필러형이다. 명동점 「힐로웨이브」와 같은 제품인지 확인되지 않았고, 같은 제품이면 `2-2 수분 부스터(약가교·비가교)`와 원리·층이 어긋날 가능성이 남는다.
- 근거: 식약처 의료기기 품목정보/첨부문서 HILOWAVE 제허14-1193호, 검색 진입점 https://emedi.mfds.go.kr/search/data/MNU20237; 원고 `book/02-ha/2-2-5-hilowave.md:88-89`.
- 고칠 방향: 명동점 제품의 제조사·허가번호를 먼저 확인한다. 같은 제품이면 2-1 이동 또는 2-2 절 정의 변경을 코디가 결정하고, 다른 제품이면 현재 허가 문단을 해당 제품 자료로 교체한다.

### W04

- `book/02-ha/2-1-4-celestella.md:12-17,30-33,73-74` · **WARN · R02**
- 무엇: 핵심 제품 근거가 TLS 인증서가 만료된 유통사 KIMES 게시물뿐이고, 유통사 자사 제품 목록에도 셀레스텔라가 없다. 제조사·허가번호·IFU가 없어 안전성 항을 검수할 수 없으며, 원고는 이를 모두 「확인 필요」로 보수적으로 남겼다.
- 근거: 한청메디컬 KIMES 게시물 https://hanchungmedical.com/KIMES2026; 자사 제품 목록 https://hanchungmedical.com/HanchungProduct.
- 고칠 방향: 정상 연결되는 제조사 또는 식약처 허가 문서를 확보할 때까지 현재 「확인 필요」를 유지하고 유통사 게시물의 사용 범위를 HA 필러·10실린지 소개 이상으로 넓히지 않는다.

### W05

- `book/02-ha/2-3-1-hyalase.md:71,127` · **WARN · R02**
- 무엇: 최소 200단위 고용량·60분 내 추가 주사 문장의 Cohen 합의 권고는 PubMed 초록만 대조했고, 원고 각주도 `(초록만 확인)`이라고 정확히 표시한다.
- 근거: Cohen JL et al., *Treatment of Hyaluronic Acid Filler-Induced Impending Necrosis With Hyaluronidase: Consensus Recommendations*, PubMed https://pubmed.ncbi.nlm.nih.gov/25964629/.
- 고칠 방향: 원문을 확보해 용량·반복 시점 문맥을 재확인하기 전까지 초록 한계 표기를 유지한다.

## 4. 회귀·완료 조건 확인

- 수정 지적과 주변 우선 문장 **34/34개**를 실제 원문 또는 1차 때 저장한 원문 사본으로 재대조했다. 이번 수정에서 새 사실 오류·출처 불일치·중대 금기 누락은 발견하지 못했다.
- 비교표는 본문의 농도·층·금기 요약과 다시 일치한다. W01 외 항 나눔 회귀는 없다.
- 교과서 평서·개조식이며 의문문·광고 어투 회귀는 없다.
- `img/REQUESTS.md`의 요청 3건과 SVG 3개의 파일명·본문 참조가 일치한다. 효소 그림 수정본은 요청의 파란 주사슬 절단·보라 가교 유지 조건을 충족한다.
- 공개 공식 출처로 닫을 수 있던 W02·W03은 닫혔다. W04는 공식 허가 자료를 찾지 못했고 W05는 원문 미확보라 SPEC 결정에 따라 WARN으로 남는다.
- 완료 조건: 기계 검사 PASS, 2차 검수 **PASS**. WARN 3건은 코디가 사용자에게 목록으로 보일 항목이며 장 진행을 막지 않는다.
