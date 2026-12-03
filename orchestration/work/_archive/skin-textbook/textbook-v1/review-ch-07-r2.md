# 07-ultrasound 장 재검수(2회차)

- 검수일: 2026-12-03
- 검수 기준: `SPEC-001-textbook-format.md` §9(R01~R16) · §10, `_RESUME.md` §2, `baseline-toc.md` §2 · §4
- 대상: `book/07-ultrasound/` 전체와 1회차 리포트 `review-ch-07.md`의 FAIL 3건 · WARN 5건
- 최종 판정: **PASS** — FAIL 0건, WARN 1건

## 1. 기계 검사와 재대조 범위

- `uv run scripts/check.py book/07-ultrasound`: **0 실패**(이번 재검수에서 1회 실행, 종료 코드 0, 출력 없음).
- 1회차에서 항 3개의 우선 대조 줄 133/133줄을 포함해 장 전체를 검수했으므로, 이번에는 지적 8건의 대상 줄과 인접 회귀를 집중 대조했다. 실제로 다시 읽은 범위는 `7-1-1-ultherapy-prime.md:24-62` 39줄, `7-1-2-shurink-universe.md:22-62,112-138` 68줄, `7-1-compare.md:1-40` 40줄, `7-2-1-sofwave.md:26-82,108-176` 126줄로 모두 273개 물리 줄이다.
- FDA K230019 PDF, Sofwave 제조사 안전 정보, 공개 전문 PMC12509472(BioC API)를 다시 열었다. K230019는 Precise가 3 PZT이고 채널당 3~5 J임을, 제조사 안전 정보는 필러 바로 위 비권장을, PMC12509472는 필러 약 1개월 뒤 여러 에너지 기기 중 소프웨이브 8명 하위군을 확인해 주었다.
- 식약처 의료기기안심책방 검색 URL은 이번 확인 시 HTTP 500으로 열리지 않았다. 다만 각주는 허가번호와 `MEDDEV_ITEM_SEQ`를 병기했고, 제조의뢰자·제조원 구분은 1회차에 식약처 품목 기록과 공개 레지스트리 필드로 대조한 값과 일치한다.
- 원고와 워커 인박스에서 집필자의 별도 「이견」은 발견되지 않았다.

## 2. 1회차 FAIL 재검수

### F01 — 제조의뢰자와 제조자 구분: 해결(PASS, R01)

- 위치: `book/07-ultrasound/7-1-1-ultherapy-prime.md:54`; `7-2-1-sofwave.md:52`
- 결과: 울쎄라피 프라임은 `제조의뢰자 Ulthera, Inc. · 제조자 Jabil Inc.`, 소프웨이브는 `제조의뢰자 Sofwave Medical Ltd. · 제조자 R.H. Electronics Ltd.와 U.S.R. Electronics systems (1987) Ltd.`로 분리되었다.
- 근거: 식약처 의료기기안심책방 `수허 09-1024 호`, `수허 21-183 호`([품목 검색](https://emedi.mfds.go.kr/search/data/list)); [A35100.03 분류 기록](https://www.aesthetic-intelligence.ai/en/registry/classification/A35100.03); [Sofwave 수허21-183 기록](https://www.aesthetic-intelligence.ai/registry/device/2021004024).
- 판정: 1회차의 사실 오류가 고쳐졌으며 추가 수정이 필요 없다.

### F02 — ②의 폐쇄 층·구조 어휘: 해결(PASS, R03 · R12)

- 위치: `book/07-ultrasound/7-1-1-ultherapy-prime.md:30-32`; `7-1-2-shurink-universe.md:28-31`; `7-1-compare.md:9-10`
- 결과: 1회차의 `넓은목근`, `피부 밑 조직`, `진피와 피하지방의 경계`, `지방층의 섬유 조직`, `근막`이 제거되고, 본문과 비교표 모두 `진피 · 피하지방 · SMAS · 근육` 등 SPEC의 12개 이름으로 정규화되었다. 깊이 수치도 본문과 비교표가 일치한다.
- 근거: `SPEC-001-textbook-format.md` D13-③, §4의 ② 규칙, R03; 울쎄라피 프라임 IFU 1016413 Rev00; 슈링크 유니버스 제허 21-831호 성능·작용원리 문서.
- 판정: SPEC 위반과 비교표 회귀가 모두 없어 추가 수정이 필요 없다.

### F03 — ⑧에 시술이 아닌 외용 행위를 둔 문제: 해결(PASS, R11)

- 위치: `book/07-ultrasound/7-1-2-shurink-universe.md:118-126`
- 결과: `스킨부스터(외용)` 문장이 삭제되었다. ⑧에는 슈링크 자체 병용 근거와 필러 위 시술 주의를 찾는 `확인 필요`만 남아, 외용 젤·분무를 별도 시술로 오인하게 하는 내용이 없다.
- 근거: Kim JS, *Continuous Microfocused Ultrasound (UF-4) 3D Analysis of Facial Lifting*, [PMC11452089](https://pmc.ncbi.nlm.nih.gov/articles/PMC11452089/) Methods; SPEC R11.
- 판정: 칸 경계 오류가 고쳐졌으며 추가 수정이 필요 없다.

## 3. 1회차 WARN 재검수

### W01 — FDA 허가 적응증의 갈래: 해결(PASS, R14)

- 위치: `book/07-ultrasound/7-1-1-ultherapy-prime.md:38-47`; `7-2-1-sofwave.md:36-45`
- 결과: 울쎄라피의 배·팔·무릎 피부 처짐과 소프웨이브의 셀룰라이트 단기 개선이 국가를 밝힌 채 `허가 적응증`으로 이동했다. 연구 근거의 아래 얼굴·기미만 `그 밖의 쓰임`에 남았다.
- 근거: FDA [Ulthera K260618](https://www.accessdata.fda.gov/cdrh_docs/pdf26/K260618.pdf) Indications for Use; FDA [SofWave K230019](https://www.accessdata.fda.gov/cdrh_docs/pdf23/K230019.pdf) Indications for Use.
- 판정: 갈래가 일관되며 추가 수정이 필요 없다.

### W02 — Precise 에너지 확인 필요: 해결(PASS, R04 · R09)

- 위치: `book/07-ultrasound/7-2-1-sofwave.md:61-67`
- 결과: Precise 행이 `압전 판 3개 · 15 mm² · 3~5 J/변환자`로 닫혔고 K230019 각주가 붙었다.
- 근거: FDA [SofWave K230019](https://www.accessdata.fda.gov/cdrh_docs/pdf23/K230019.pdf) pp. 5-7(`3 piezoelectric ceramic plates`, `3-5 Joule per PZT`).
- 판정: 공개 출처로 닫을 수 있던 확인 항목이 정확히 반영되었다.

### W03 — 소프웨이브·필러 병용 조건: 해결(PASS, R01 · R11)

- 위치: `book/07-ultrasound/7-2-1-sofwave.md:117-119,127-134`
- 결과: 국내 허가상 `피부 필러 시술을 받은 환자` 금기를 먼저 밝히고, 연구가 허가 병용 방법이 아님을 두 차례 명시했다. 연구도 18명 전체·세 에너지 기기·소프웨이브 8명·약 1개월 간격으로 제한해 서술했으며, 제조사의 필러 바로 위 비권장을 별도로 적었다.
- 근거: Oku M, Oku K, [PMC12509472](https://pmc.ncbi.nlm.nih.gov/articles/PMC12509472/) Methods/Results; [Sofwave Safety Information](https://sofwave.com/safety-information) §1.3; 식약처 수허21-183 사용시주의사항.
- 판정: 허가사항과 제한적인 연구 조건의 우선순위가 분명해져 추가 수정이 필요 없다.

### W04 — 타 제품 IFU를 슈링크 금지 근거로 쓴 문제: 해결(PASS, R01)

- 위치: `book/07-ultrasound/7-1-2-shurink-universe.md:122-126`
- 결과: 울쎄라피 프라임 IFU를 슈링크 유니버스의 병용 금지 근거로 사용한 문장이 삭제되었다. 슈링크 자체 문서를 찾는 `확인 필요`로 정직하게 남겼다.
- 근거: [Ultherapy PRIME IFU 1016413 Rev00](https://merzaesthetics.com/app/uploads/2026/08/1016413IFU_Rev00_US.pdf) §2.3은 Ulthera System에만 적용된다.
- 판정: 제품 간 근거 전용 문제가 없어 추가 수정이 필요 없다.

### W05 — 초록만 확인한 출처와 식약처 접근 한계: 일부 잔존(WARN, R02)

- 위치: `book/07-ultrasound/7-1-1-ultherapy-prime.md:140-151`; `7-1-compare.md:21-22`; `7-1-2-shurink-universe.md:145`; `7-2-1-sofwave.md:156-159`; 각 파일의 식약처 각주
- 무엇: `(초록만 확인)` 각주는 현재도 17개다. SPEC R02에 따라 사실 오류가 없어도 WARN이다. 식약처 각주는 고정 404 주소 대신 허가번호·품목기준코드·검색 경로를 병기하도록 개선되었지만, 재검수 시 검색 서버가 HTTP 500을 반환해 첨부 원문을 다시 열 수 없었다.
- 근거: 위 17개 각주의 표기와 PubMed 초록; 식약처 [의료기기안심책방 품목 검색](https://emedi.mfds.go.kr/search/data/list); `SPEC-001-textbook-format.md` R02.
- 고칠 방향: 공개 전문·IFU·허가문서로 교체할 수 있는 효과율·지속·병용·안전 문장을 우선 교체한다. 식약처 서버가 정상화되면 허가번호와 `MEDDEV_ITEM_SEQ`로 첨부문서를 재확인한다.

## 4. 회귀·나머지 체크리스트

- **빠진 중대 금기·부작용(R05): PASS.** 수정 구간 주변에서 기존 허가·IFU상 열린 상처, 심한/낭성 여드름, 이식 전자장치·금속, 필러 관련 제한, 화상·신경·색소 이상이 유지되었고 새 누락은 찾지 못했다.
- **항 나눔(R10 · R15): PASS.** 울쎄라피 프라임과 슈링크 유니버스는 영상·카트리지·모드 설계 차이로 별도 항, 비집속 평행 빔 소프웨이브는 별도 절로 둔 근거가 유지되었다.
- **문체·개조식·광고(R06 · R07 · R13): PASS.** 수정 구간에 의문문·권유·광고 어투·문단형 회귀가 없다.
- **비교표(R12): PASS.** `7-1-compare.md:9-10`은 수정된 적응증과 ② 폐쇄 어휘를 본문과 일치하게 반영했다.
- **그림 요청·그림(R08): PASS.** `img/REQUESTS.md:1-26`과 SVG 3개는 본문의 깊이·배열·평행 빔·냉각 설명과 계속 일치한다. 이번 수정으로 그림 내용이 바뀔 필요는 없다.
- **확인 필요(R09): PASS.** 현재 12개 표기(비교표 중복을 제외하면 11개 고유 항목) 중 1회차에 공개 출처로 닫을 수 있었던 Precise 에너지는 닫혔다. 나머지는 병원 프로토콜, 제조사 값, 제품별 병용·재시술 근거가 필요한 항목으로 유지하는 것이 타당하다.
- **title·hub(R16): PASS.** 세 항의 title, `hub: [PRC-311, 제품명]`, 진료항목 배정은 1회차 PASS 상태를 유지한다.

## 5. 완료 조건 판단

- 1회차 FAIL 3건은 모두 해결되었고 WARN 5건 중 4건도 해결되었다. 수정 구간 주변에서 새 사실 오류·출처 불일치·중대 금기 누락·SPEC 위반은 찾지 못했다.
- 기계 검사 0 실패, 검수 FAIL 0건이므로 SPEC §10의 장 완료 조건을 충족한다. 초록 전문 미열람과 식약처의 일시적 접근 한계 1건은 R02 WARN으로 코디네이터에게 넘기며 장 진행을 막지 않는다.
