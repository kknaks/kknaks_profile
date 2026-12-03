# 00-basics 장 2차 검수

- 검수일: 2026-12-03
- 최종 판정: **FAIL**
- 기계 검사: `uv run scripts/check.py book/00-basics` 종료 코드 0, 실패 0.
- 재검수 범위: 1차 FAIL 7건·WARN 4묶음을 먼저 항목별로 확인했고, 수정 주변과 새 SVG 7개를 보았다. 본문 사실 bullet 192줄 중 이번 회차에서 출처를 우선 재대조한 범위는 `index` 7/7, `0-1` 15/55, `0-2` 7/44, `0-3` 10/36, `0-4` 6/50, 합계 45/192줄이다. 1차에서 이미 열어 대조한 나머지 줄을 처음부터 다시 열지는 않았다.
- 그림 검수: SVG 7개를 모두 Chrome 1200×760 PNG로 렌더해 라벨·방향·층 순서를 본문과 출처에 대조했다. 6개는 PASS, `0-1-skin-layers.svg`만 FAIL이다.

## FAIL

### F01 · 허브에 네 깊이를 ‘같은 약’의 차이로 묶은 문장이 남아 있음

- `book/00-basics/index.md:14` · **FAIL · R01**
- 무엇: `0-3-injection-planes.md:9`는 1차 F03 요청대로 `약과 시술에 따라`로 고쳐졌지만, 장 허브는 여전히 `같은 약도 … 근육 안 · 진피 · 피하 · 골막 위`라고 적는다. 그러나 BOTOX 허가사항은 근육 내·진피 내 투여를, VOLUMA XC는 별도의 히알루론산 필러로서 피하·골막 위 투여를 각각 설명한다. 서로 다른 약을 합쳐 ‘같은 약’으로 일반화할 근거는 없다.
- 근거: [BOTOX Prescribing Information · US FDA, p.1](https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/103000s5309lbl.pdf) — `for intramuscular ... or intradermal use`; [JUVÉDERM VOLUMA XC SSED · US FDA, p.1](https://www.accessdata.fda.gov/cdrh_docs/pdf11/P110033B.pdf) — `deep (subcutaneous and/or supraperiosteal) injection`.
- 고칠 방향: `약과 시술에 따라 놓는 깊이와 작용 대상이 달라진다`로 `0-3:9`와 맞춘다. 같은 약의 비교를 남길 거면 BOTOX의 근육 내·진피 내 예시만 쓴다.

### F02 · 층 그림이 골막 아래에 깊은 근막을 또 하나의 순차 층으로 그림

- `book/00-basics/img/0-1-skin-layers.svg:34-45` · **FAIL · R03 · R08**
- 무엇: 렌더된 그림은 `깊은 지방 → 골막 → 깊은 근막`으로 별도의 평행 띠를 쌓는다. 인용한 SMAS 문서의 5번째 층 `periosteum and deep fascia`는 두 구조를 상하로 쌓은 순차가 아니라 안면 부위에 따른 같은 깊은 층의 구조다. 골막은 뼈의 바깥 표면을 덮는 막이므로, 골막보다 더 깊은 연부조직 띠은 독자에게 해부 순서를 틀리게 보여 준다. `REQUESTS.md:3-6`도 ‘골막과 깊은 근막’을 순차 라벨로 모두 요구해 그림 오류를 유도했다.
- 근거: [Anatomy, Skin, Superficial Musculoaponeurotic System (SMAS) Fascia · NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK519014/) — `Layer 5: Periosteum and deep fascia`; [Histology, Periosteum And Endosteum · NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/sites/books/NBK557584/) — 골막은 뼈의 바깥 표면을 덮는다. 본문도 `0-1-skin-layers.md:109-110`에서 같이 정의한다.
- 고칠 방향: 맨 아래를 하나의 `5번째 층: 골막 또는 깊은 근막(부위에 따름)`으로 보이게 그리거나, 현재 단면을 뼈 위 부위로 정했다면 `골막 → 뼈`로 끝낸다. `REQUESTS.md:3-6`의 라벨 요구도 같이 고친다.

## WARN

### W01 · `(초록만 확인)` 각주 18건이 남아 있음

- `book/00-basics/index.md:34`; `book/00-basics/0-1-skin-layers.md:120,123`; `book/00-basics/0-2-concerns.md:82,83,87,88`; `book/00-basics/0-3-injection-planes.md:72,73,75,76,78`; `book/00-basics/0-4-energy-tissue.md:97-99,110-112` · **WARN · R02**
- 무엇: 1차 19건에서 1건은 줄었지만 18건은 여전히 초록·서지만 확인한 표시다. SPEC R02에 따라 WARN을 유지한다.
- 근거: 각 줄의 PubMed·NCBI Bookshelf 문서와 SPEC-001 §9 R02.
- 고칠 방향: 원문을 구할 수 있는 문서는 원문으로 다시 대조하고 표시를 제거한다. 유료 원문은 현재 문장이 초록 범위를 넘지 않는지만 유지 확인한다.

## 1차 지적 항목별 재판정

| 1차 항목 | 2차 판정 | 근거·비고 |
|---|---|---|
| F01 피하지방·비타민 D | **PASS** | `0-1:25,42-43` — 비타민 D3는 표피 각질형성세포로 옮겨졌고, 피하지방에는 저장·완충·보온·연결 기능만 남았다. |
| F02 여드름 흉터 80~90% | **PASS(집필 쪽 이견 수용)** | `0-2:60-61` — Europe PMC 원문 §3에 `Eighty to ninety percent ... atrophic scars`와 바로 다음 소절의 `ratio 3:1`이 모두 있다. 1차 F02는 검수 오류였다. [원문 XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2958495/fullTextXML) |
| F03 네 깊이·같은 약 | **부분 PASS / 허브 FAIL** | `0-3:9`는 수정됨. `index:14`는 F01로 남음. |
| F04 골막 위 안전성 일반화 | **PASS** | `0-3:53-63` — 눈물고랑·눈둘레 제한과 위험 구역을 함께 적고, 얼굴 전체는 `확인 필요`로 남겼다. |
| F05 0-1 그림 근거 범위 | **PASS** | 층·부속 구조·귀밑샘을 SVG 3개와 출처 3개로 분리했다. 단, 층 SVG의 표현 오류는 새 F02다. |
| F06 0-3 그림 근거 범위 | **PASS** | BOTOX와 VOLUMA 그림을 분리했고 각 허가사항과 맞다. |
| F07 0-4 그림 근거 범위 | **PASS** | 집속 초음파와 레이저 박피 그림을 분리했고 각 출처가 그림 범위를 받침한다. |
| W01 공개 출처로 닫을 수치 3건 | **PASS** | `0-1:26-27`, `0-4:46-47,69`에 조건·범위를 보존해 추가했다. |
| W02 초록만 확인 | **WARN 유지** | 18건. 위 W01. |
| W03 NCBI Bookshelf 열람 제한 | **이번 표본은 PASS** | NCBI의 `/sites/books/` 경로와 검색 색인으로 SMAS·골막 핵심 문구를 열어 대조했다. 전체 53줄 재대조는 이번 재검수 범위에 넣지 않았다. |
| W04 그림 실파일 없음 | **해소** | SVG 7개가 있고 모두 렌더했다. 6개 PASS, 1개는 새 F02. |

## 그림별 판정

| 그림 | 판정 | 본문·출처 대조 |
|---|---|---|
| `img/0-1-skin-layers.svg` | **FAIL** | 골막 아래에 깊은 근막을 순차 층으로 그림(F02). |
| `img/0-1-skin-appendages.svg` | PASS | 표피–유두진피–그물진피–피하지방 순서와 혈관·신경·모낭·땀샘·피지샘 라벨이 `0-1:32-38,67`과 맞다. |
| `img/0-1-parotid.svg` | PASS | 귀밑샘 얕은 엽이 아래턱뼈 가지·깨물근 뒷부분을 덮고 앞·뒤 방향이 `0-1:99,103-104`와 맞다. |
| `img/0-3-injection-depth.svg` | PASS | 진피 내 다점·근육 내 두 깊이와 땀샘 표시가 BOTOX 허가사항과 `0-3:11-20`에 맞다. |
| `img/0-3-filler-depth.svg` | PASS | 피하·골막 위 두 깊이가 VOLUMA SSED와 `0-3:15-17,49`에 맞다. |
| `img/0-4-energy-depth.svg` | PASS | 1.5 mm 얕은 진피·3.0 mm 깊은 진피·4.5 mm SMAS·넓은목근, 표피·유두진피 손상 없음이 `0-4:14,31-32`와 맞다. |
| `img/0-4-laser-depth.svg` | PASS | 전면 박피·박피 프랙셔널·비박피 프랙셔널의 기화/응고 MTZ 구분이 `0-4:16-18,75-85`와 맞다. |

## 기타 판정

- 빠진 중요 금기·심각한 부작용(R05): 0장은 시술별 8칸이 아닌 기초 개념 장이므로 해당 없음. 허가사항을 직접 설명하는 주사 예시의 위험은 `0-3:21-24`에 유지됨.
- 항 나눔(R10·R15): 기초 원리 4절의 분리는 baseline과 맞고, 성분·설계가 다른 제품을 하나의 제품 항으로 묶은 구조는 없다. 단, `index:14`의 개념 일반화는 F01로 차단한다.
- 어투·개조식(R06·R07): 본문 의문문 0, 권유·광고 어투 0, 문단형 사실 서술 0이다. 출처 제목의 영문 의문문은 본문 어투 검사에서 제외했다.
- 비교표(R12): 없음. 0장은 기초 장으로 해당 없음.
- `확인 필요`(R09): `0-3:62` 한 건만 남았다. 눈밑 밖 얼굴 전체에 대한 골막 위 주사의 혈관 안전성을 하나의 공개 출처로 일반화할 수 없어 유지가 맞다.

## 완료 조건 판정

- 1단계 기계 검사: **PASS**(실패 0).
- 2단계 내용 검수: **FAIL**(FAIL 2건, WARN 1묶음).
- 다음 조치: `index.md:14`와 `img/REQUESTS.md:3-6`/`img/0-1-skin-layers.svg:34-45`를 고친 뒤 1단계부터 다시 수행한다.
