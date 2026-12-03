# 10-light 장 검수 리포트

- 검수일: 2026-12-03
- 범위: `book/10-light/` 전체
- 최종 판정: **FAIL**
- 기계 검사: `uv run scripts/check.py book/10-light` **0 실패**(종료 코드 0, 출력 없음)

## 판정 요약

| 등급 | 건수 | 요약 |
|---|---:|---|
| FAIL | 3 | BBL 운용 설명서의 중요 금기 누락; LED 그림이 확인하지 못한 층 도달을 시각적으로 단정; 0-2 밖의 상태를 `고민:` 값으로 사용하고 사마귀·튼살을 흉터에 묶음 |
| WARN | 3 | 공개 식약처 자료로 BBL HERO의 국내 허가 정보를 일부 닫을 수 있음; FDA 510(k)를 단순히 ‘허가’로 부름; IPL 부작용 근거의 적용 범위를 넓힘 |
| PASS | 8 | 기계 검사, 주요 원리·수치·효과, 단위, 항 나눔, title·hub, 어투·개조식, 광고 어투, 비교표 해당 없음 |

## 출처 대조 범위

각주가 붙은 사실 줄은 `index.md` 7줄, BBL 75줄, LED 37줄로 총 119줄이다. 이 가운데 원리·닿는 층·단위·효과·부작용·금기·수치·단정 문장을 우선해 83/119줄을 원문에서 대조했다. KOS 매핑 원본은 지정 경로에서 찾지 못해 index의 진료항목 배정과 항 frontmatter의 허브는 원고·baseline·기존 매핑 산출물끼리 대조했다.

| 항 | 대조한 줄 / 전체 사실 줄 | 결과 |
|---|---:|---|
| `index.md` | 7 / 7 | BBL·LED 원리와 항 나눔 근거 일치 |
| 10-1-1 BBL | 49 / 75 | FDA·제조사 사양·효과 수치·Chang 연구는 일치; IFU 금기 누락 |
| 10-2-1 LED | 27 / 37 | 파장·깊이·효과·부작용 수치는 일치; 그림과 고민 필드 문제 |

실제로 연 주요 출처는 FDA K032460·K101916 원문, Sciton BBL HERO 사양·Forever Clear·Forever Young·SkinTyte·사후관리 자료, Sciton JOULE Operator Manual, Chang et al. PMC 전문, Husain et al. PMC 전문, Jagdeo et al. Wiley 공개 PDF, Ablon·Opel PMC 전문이다. Sciton 환자 브로슈어 PDF는 검수 도구에서 직접 열리지 않았고, 해당 PDF에만 의존하는 비우선 문장은 대조 수에서 제외했다.

## FAIL

### F1. BBL 제조사 운용 설명서의 중요 금기가 ⑦에서 빠졌다

- 위치: `book/10-light/10-1-1-bbl.md:119-127`
- 무엇: 원고는 이소트레티노인, 광과민 약, 상처 회복·응고 문제, 햇빛 노출만 적고 IFU 목록은 `〔확인 필요〕`로 남겼다. 공개된 Sciton JOULE BBL 운용 설명서에는 임신, 활동성 감염 또는 면역 저하, 태닝 피부, 피부암·특히 악성 흑색종 병력, 켈로이드 흉터 병력, 피부 유형 VI가 금기로 명시되어 있으나 모두 빠졌다. 항응고제·고용량 아스피린도 현재의 넓은 “혈액 응고에 영향을 주는 약”보다 구체적이다.
- 근거: Sciton, `JOULE Operator Manual`, §9.11.2 Contraindications, p.204, https://static1.squarespace.com/static/5b7f0ec11aef1d9ac2fa689d/t/5b89b5b80ebbe81299e6a578/1535751631801/Joule%2BOperator%2BManual%2BRev%2BY.pdf#page=204
- 고칠 방향: 운용 설명서의 금기를 ⑦에 빠짐없이 보충하고, 국내 mJoule/BBL HERO IFU를 확보하면 그 문서를 우선해 차이를 갱신한다. 피부 유형 I~V 문장은 “VI는 금기”와 함께 써서 안전 경계를 분명히 한다.
- 판정 근거: **FAIL · R05** — 제조사 IFU의 중요 금기·경고 누락.

### F2. LED 깊이 그림이 본문에서 ‘확인 필요’로 둔 층 도달을 사실처럼 그린다

- 위치: `book/10-light/img/10-2-1-led-depth.svg:39-48,70-83`; 관련 본문 `book/10-light/10-2-1-led.md:21-30`; 요청 `book/10-light/img/REQUESTS.md:4-6`
- 무엇: 본문은 부위별 피부 두께 근거가 없어 5~10 mm 적외선이 피하지방까지 닿는지 확인 필요라고 적었다. 그러나 그림은 임의의 표피·진피·피하지방 경계 위에 화살표를 겹쳐 적외선 끝을 피하지방 깊숙이, 적색광 끝을 진피 안에 배치한다. “화살표 끝이 어느 층에 닿는지는 표시하지 않는다”는 요청 문구와 달리 단면 위 위치 자체가 층 도달을 표시한다. 청색·황색·적색·적외선 화살표 길이도 같은 mm 눈금 비율이라고 보기 어렵다.
- 근거: Opel et al., `Light-emitting Diodes: A Brief Review and Clinical Experience`, Table 1은 깊이를 청색 `<1 mm`, 황색 `0.5–2 mm`, 적색 `2–3 mm`, 적외선 `5–10 mm`로 제시하면서 deepest target을 각각 epidermis, papillary dermis, adnexa, adnexa and reticular dermis로 적는다. 개인 얼굴의 층 경계 두께를 제시하지 않는다. https://pmc.ncbi.nlm.nih.gov/articles/PMC4479368/
- 고칠 방향: 깊이 막대와 피부 층 단면을 분리하거나 층 경계를 없애고 동일한 mm 축 위에서만 네 깊이를 비교한다. 피부 단면을 유지하려면 부위별 층 두께 근거를 추가하고, 그 근거에 맞춰 경계와 화살표를 다시 그린다.
- 판정 근거: **FAIL · R08** — 그림이 본문·근거의 불확실성과 어긋남.

### F3. `고민:` 필드에 허용 이름 밖의 상태를 넣고 서로 다른 병변을 ‘흉터’에 묶었다

- 위치: `book/10-light/10-1-1-bbl.md:38-41`, `book/10-light/10-2-1-led.md:39-40`
- 무엇: SPEC은 ③의 `고민:` 값에 0-2 고민 이름(주름·처짐·볼륨·색소·모공·흉터·땀)만 쓰도록 한다. 원고는 여드름·혈관 병변·털 제거·시술 뒤 회복을 “0-2 고민 이름 밖”이라고 스스로 표시하면서도 `고민:` 필드에 넣었다. 또한 BBL line 38은 FDA 문서가 사마귀·흉터·튼살을 서로 병렬인 피부 병변으로 열거한 것을 `고민: 흉터` 아래 한데 묶어, 사마귀와 튼살이 흉터의 하위 종류인 것처럼 읽히게 한다.
- 근거: SPEC-001 §4 ③과 §9 R01·R11. FDA K101916은 “cutaneous lesions including warts, scars and striae”를 병렬로 열거한다. https://www.accessdata.fda.gov/cdrh_docs/pdf10/K101916.pdf
- 고칠 방향: `고민:`에는 허용 이름만 남긴다. FDA 사용목적을 보존해야 하면 허용 필드 밖의 보충 설명으로 분리하되 ③ 구조 규칙을 지키고, `흉터`에는 실제 흉터만 연결한다. 여드름·혈관 병변·털 제거·시술 뒤 회복은 별도 범위 메모 또는 적절한 taxonomy 확정 뒤 싣는다.
- 판정 근거: **FAIL · R01·R11** — 출처의 병변 분류를 바꾸고 ③ 필드 계약을 위반함.

## WARN

### W1. BBL HERO 국내 허가 정보는 공개 자료로 일부 닫을 수 있다

- 위치: `book/10-light/10-1-1-bbl.md:42,59,121`
- 무엇: 원고는 BBL HERO의 식약처 품목명·허가번호·사용목적을 모두 확인 필요로 남겼다. 그러나 원고가 싣는 기기 사진은 본체에 `mJoule`이라고 표시되고, Sciton 공식 자료는 mJOULE의 BBL 모듈을 BBL HERO로 식별한다. 식약처 공개 허가 기록에는 mJoule이 `수허 21-192호`이고, 사용목적에 펄스광선조사기(IPL)가 포함된다. 다만 병원 현장 기기가 사진과 같은 mJoule인지와 국내 IFU 전체는 최종 확인이 필요하다.
- 근거: 식약처 의료기기전자민원시스템 검색(모델명 mJoule, 허가번호 수허 21-192호), https://emedi.mfds.go.kr/search/data/list ; Sciton mJOULE 공식 자료, https://sciton.com/downloads/mJoule_Brochure_9-23.pdf ; 원고 사진 `assets/devices/2_리프팅/BBL히어로.jpg`.
- 고칠 방향: 공개 자료로 품목명·허가번호·IPL 사용목적을 적고, “명동점 현장 본체가 mJoule인지”와 국내 IFU 금기·경고만 확인 필요로 좁힌다.
- 판정 근거: **WARN · R09** — 공개 출처로 닫을 수 있는 범위를 남김.

### W2. FDA 510(k)를 단순히 ‘허가’라고 부르면 승인으로 오해할 수 있다

- 위치: `book/10-light/10-1-1-bbl.md:18,36-45`
- 무엇: K032460·K101916은 미국 FDA의 510(k) clearance 문서인데 원고는 “FDA 허가 문서”, “허가 적응증”이라고만 적는다. 실질적 동등성에 따른 510(k) clearance와 PMA approval을 구분하지 않아 비전공 독자가 FDA 승인으로 읽을 수 있다.
- 근거: FDA K032460·K101916 510(k) Summary/Indications for Use, https://www.accessdata.fda.gov/cdrh_docs/pdf3/K032460.pdf , https://www.accessdata.fda.gov/cdrh_docs/pdf10/K101916.pdf
- 고칠 방향: “미국 FDA 510(k) 사용목적” 또는 “510(k) clearance 문서”로 통일하고, 국내 식약처 허가와 구분한다.
- 판정 근거: **WARN · R01** — 출처의 규제 절차보다 넓게 읽히는 표현.

### W3. IPL 중대 부작용 문장이 근거의 적용 범위를 넓힌다

- 위치: `book/10-light/10-1-1-bbl.md:115`
- 무엇: Husain 리뷰의 물집·딱지·색소 이상·드문 흉터 문장은 IPL을 포함한 제모 치료 맥락에 제시되어 있다. 원고는 이를 모든 “레이저·IPL 치료 뒤”의 일반 부작용으로 확장했다. BBL 사후관리 자료가 물집·흉터·색소 이상을 별도로 뒷받침하므로 결론 자체는 타당하지만 현재 각주 짝은 조건이 넓다.
- 근거: Husain & Alster, `The role of lasers and intense pulsed light technology in dermatology`, hair removal section, https://pmc.ncbi.nlm.nih.gov/articles/PMC4745852/ ; Sciton BBL Patient Pre and Post-Care Instructions, https://sciton.com/postCareFlyers/2600-023-12_BBL_Patient_PostCare.pdf
- 고칠 방향: BBL 문장에는 Sciton 사후관리 자료를 직접 달고, Husain 근거는 제모 맥락임을 밝히거나 일반 IPL 안전성 근거로 교체한다.
- 판정 근거: **WARN · R01** — 출처보다 넓은 조건으로 일반화함.

## PASS

- **기계 검사:** 실패 0건이다.
- **주요 수치:** BBL 420~1400 nm, 최대 30 J/cm², 최대 200 ms, 최대 4 pps와 필터·냉각·스폿 사양은 해당 BBL HERO 사양표와 일치한다. LED의 `<1`, `0.5~2`, `2~3`, `5~10 mm` 범위도 Opel 원문과 일치한다.
- **효과 근거:** LED 주름 26%·33%·36%, 여드름 21/22 재발, 6개월 이상 추적 필요, 경미한 부작용과 18개월 안전성 문장은 Jagdeo 원문과 일치한다. BBL의 5명·3회·4주 간격, 2,265/1,293 RNA 수치와 Sciton 연구비 표기도 Chang 전문과 일치한다.
- **항 나눔:** BBL 클리어·포에버영·스킨타이트는 같은 BBL 기기의 모드이고 HERO는 기기 세대 이름이므로 한 항+모드 표가 D4에 맞는다. LED 진료항목 하나를 한 항으로 둔 것도 baseline과 맞는다.
- **title·hub:** baseline 토큰과 title이 일치한다. frontmatter의 합집합은 baseline의 PRC-006·007·543과 제품 별칭 허브를 포함하며 index 배정과 서로 어긋나지 않는다. KOS 원본 미열람 제한은 위 대조 범위에 별도 명시했다.
- **어투·개조식·광고:** 의문문 0건, 구매·권유 문장 0건, 노골적인 제조사 홍보 문구의 전재 0건이다. 제조사 주장에는 “제조사가 적는다”라고 범위를 표시했다.
- **비교표:** 절마다 항이 하나라 비교표가 없는 것이 규칙에 맞다. BBL 내부 모드 표는 본문의 클리어·포에버영·스킨타이트 설명과 일치한다.
- **그림 요청:** `REQUESTS.md`의 네 깊이 숫자와 본문 숫자는 맞지만, 실제 SVG의 층 배치 문제는 F2로 판정했다.
- **확인 필요:** LED 기기 이름·출력·IFU와 BBL의 실제 명동점 모드·필터는 공개 출처만으로 확정하지 않았다. 지점 확인이 필요하다.

## 완료 조건

현재는 F1~F3 때문에 codex 검수 PASS 조건을 충족하지 못한다. BBL 금기를 보충하고, LED 깊이 그림을 미확인 층 경계와 분리하며, ③의 고민 필드를 taxonomy에 맞게 고친 뒤 기계 검사부터 재검수해야 한다. 기존에 깨진 무관한 검사 실패는 없었고, 저장소 파일은 수정하지 않았다.
