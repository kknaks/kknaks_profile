# 00-basics 장 3차 검수

- 검수일: 2026-12-03
- 최종 판정: **PASS (WARN 1묶음)**
- 기계 검사: `uv run scripts/check.py book/00-basics` 종료 코드 0, 실패 0.
- 재검수 범위: 2차 FAIL 2건과 WARN 1묶음을 항목별로 다시 확인하고, 수정된 문장·그림의 주변 회귀를 보았다. 전체 사실 bullet을 처음부터 다시 대조하지 않았으며, 2차에서 대조한 45/192줄 가운데 이번 수정과 직접 관련된 `index.md:10-15`, `0-1-skin-layers.md:9-14`, `0-3-injection-planes.md:7-16` 및 그림 요청·SVG를 공식 출처와 다시 대조했다.
- 그림 검수: `img/0-1-skin-layers.svg`를 Chrome 1600×1000 PNG(`/tmp/review-ch00-r3-render/0-1-skin-layers.png`)로 재렌더했다. 라벨 잘림·겹침이 없고, 맨 아래가 `골막 또는 깊은 근막(부위에 따름)` 한 띠로 끝나므로 이전 F02는 해소됐다.

## 2차 FAIL · WARN 재판정

| 2차 항목 | 3차 판정 | 파일:줄 · 근거 · 판정 이유 |
|---|---|---|
| F01 허브의 ‘같은 약’ 일반화 | **PASS** | `book/00-basics/index.md:14`가 `약과 시술에 따라`로 수정되어 `book/00-basics/0-3-injection-planes.md:9`와 일치한다. BOTOX 허가사항은 근육 내·진피 내 투여를 명시하고, VOLUMA XC SSED는 별개 제품의 피하·골막 위 투여를 명시하므로 현재 문장은 두 출처 범위를 넘지 않는다. 근거: [BOTOX Prescribing Information · US FDA, p.1](https://www.accessdata.fda.gov/drugsatfda_docs/label/2019/103000s5309lbl.pdf), [JUVÉDERM VOLUMA XC SSED · US FDA, p.1](https://www.accessdata.fda.gov/cdrh_docs/pdf11/P110033B.pdf). |
| F02 골막 아래 깊은 근막을 별도 띠로 쌓은 그림 | **PASS** | `book/00-basics/img/REQUESTS.md:3-6`은 맨 아래 한 띠를 요구하고, `book/00-basics/img/0-1-skin-layers.svg:34-35,43-44`도 실제로 한 띠와 `골막 또는 깊은 근막(부위에 따름)` 라벨만 둔다. NCBI SMAS 문서는 5번째 층을 `Periosteum and deep fascia`로 묶고, 골막 문서는 골막이 뼈의 바깥 표면을 덮는다고 설명한다. 따라서 이전처럼 골막 아래에 다른 연부조직을 쌓는 오해가 없다. 근거: [Anatomy, Skin, Superficial Musculoaponeurotic System (SMAS) Fascia · NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/sites/books/NBK519014/), [Histology, Periosteum And Endosteum · NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/sites/books/NBK557584/). |
| W01 초록만 확인한 각주 | **WARN 유지(18→16건)** | 아래 W01. 2차보다 2건 줄었으나 원문 전체 대조가 끝나지 않은 각주가 남았다. |

## WARN

### W01 · `(초록만 확인)` 각주 16건이 남아 있음

- `book/00-basics/index.md:34`; `book/00-basics/0-1-skin-layers.md:120,123`; `book/00-basics/0-2-concerns.md:82,83,87,88`; `book/00-basics/0-3-injection-planes.md:72,73,75,76,78`; `book/00-basics/0-4-energy-tissue.md:99-101,113` · **WARN · R02**
- 무엇: 2차의 18건에서 16건으로 줄었지만, 원문 전체가 아니라 초록·서지만 확인한 표시가 남았다. 이번 수정 범위의 단정 문장과 그림 오류를 되살리는 내용은 발견하지 않았으나 SPEC R02에 따라 출처 품질 WARN을 유지한다.
- 근거: 각 줄의 PubMed 문서와 SPEC-001 §9 R02.
- 고칠 방향: 공개 원문이 있는 문서는 원문으로 다시 대조하고 표시를 제거한다. 유료 원문은 현재 서술이 초록 범위를 넘지 않는지 유지 확인한다.

## 회귀 검수

- `book/00-basics/index.md:10-15`: 수정된 `index.md:14` 주변의 피부층·노화·에너지 원리 문장과 각주 연결에 회귀 없음.
- `book/00-basics/0-1-skin-layers.md:9-14`: 그림 캡션·그림 근거가 수정된 SVG 및 요청과 일치한다. 표피 → 진피 → 피하지방 → SMAS → 표정 근육 → 깊은 지방 → 골막 또는 깊은 근막의 방향과 라벨이 맞다.
- `book/00-basics/img/0-1-skin-layers.svg:22-47`: 세로 화살표는 겉에서 깊은 쪽으로 향하고, 표정 근육 연결선은 SMAS를 지나 진피 쪽으로 이어진다. 진피 라벨은 한 띠 가운데 하나이며 모든 요청 글자가 렌더 안에 들어온다.
- 2차에서 PASS였던 나머지 SVG 6개는 이번 수정 대상이 아니며, 본문 참조 파일명과 REQUESTS 항목은 유지됐다.
- FDA 직접 PDF 4종을 브라우저로 다시 열어 BOTOX 투여 경로, VOLUMA XC의 피하·골막 위 깊이, Ulthera 문서번호·표시 내용을 확인했다. 명시된 URL은 실제 문서로 열려 R02 접근 실패로 판정하지 않았다.

## 기타 판정

- 빠진 중요 금기·심각한 부작용(R05): 0장은 시술별 8칸이 아닌 기초 개념 장이므로 해당 없음. 주사 예시의 위험 설명은 `0-3-injection-planes.md:21-24`에 유지됐다.
- 항 나눔(R10·R15): 기초 원리 4절 구성이 baseline과 맞고, 서로 다른 제품을 하나의 제품 항으로 묶은 구조는 없다.
- 어투·개조식(R06·R07): 본문 의문문 0, 권유·광고 어투 0, 문단형 사실 서술 0이다. 출처 제목의 영문 의문문은 제외했다.
- 비교표(R12): 없음. 기초 장으로 해당 없음.
- 그림 일치(R03·R08): 2차 F02 수정본은 본문·REQUESTS·출처와 일치한다. 그림 수정 대기 상태가 아니다.
- `확인 필요`(R09): `0-3-injection-planes.md:62` 한 건만 남았다. 눈밑 밖 얼굴 전체에서 골막 위 주사의 혈관 안전성을 일반화할 공개 근거가 부족하므로 유지가 맞다.

## 완료 조건 판정

- 1단계 기계 검사: **PASS**(실패 0).
- 2단계 내용 검수: **PASS**(FAIL 0건, WARN 1묶음).
- 남은 조치: 필수 수정 없음. 출처 품질을 높이려면 W01의 초록 확인 16건을 원문 대조로 순차 해소한다.
