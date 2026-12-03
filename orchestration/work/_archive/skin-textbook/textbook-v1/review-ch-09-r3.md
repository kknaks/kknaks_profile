# 09-laser 장 재검수(3회차)

- 검수일: 2026-12-03
- 기준: SPEC-001 §9(R01~R16)·§10, `_RESUME.md` §2, baseline §2·§4
- 대상: `book/09-laser/` 전체와 2차 리포트 `review-ch-09-r2.md`
- 최종 판정: **PASS**(FAIL 0 · WARN 3)

## 1. 기계 검사와 재대조 범위

- `uv run scripts/check.py book/09-laser`: **0 실패**(1회 실행, 종료 코드 0, 출력 없음).
- 2차 리포트의 FAIL 3건·WARN 3건을 먼저 확인하고 수정 주변을 회귀 검수했다. 각주가 붙은 사실 줄 가운데 피코라이트 10/50줄, 제네시스 28/28줄, eCO2 24/52줄, 아발란체 20/50줄, 소프라노 24/55줄, 포트라 14/42줄을 다시 대조했다.
- [FDA Cutera GenesisPlus K122493](https://www.accessdata.fda.gov/cdrh_docs/pdf12/K122493.pdf), [FDA eCO2 3D K244060](https://www.accessdata.fda.gov/cdrh_docs/pdf24/K244060.pdf), [Picolite 제조사 사양](https://soodogroup.com/en/product/picolite/), [PubMed PMID 37787104](https://pubmed.ncbi.nlm.nih.gov/37787104/), [PubMed PMID 24703259](https://pubmed.ncbi.nlm.nih.gov/24703259/)과 PMID 38348577 초록을 실제로 다시 열었다.
- 식약처 동적 첨부문서와 유료 전문은 이번 환경에서 직접 다시 열지 못했다. 해당 한계는 아래 WARN과 원고의 `(초록만 확인)`·`〔확인 필요〕` 표기에 남아 있다.

## 2. 2차 FAIL 처리 결과

| 2차 지적 | 3차 판정 | 확인 결과 |
|---|---|---|
| F01 아발란체 턱 반응을 `지속`으로 분류 | **PASS(수정됨)** | `9-4-1-avalanche.md:66-72`에서 해당 문장을 삭제했다. ⑥에는 나타나는 때·지속·반복 주기에 맞는 문장만 남았다. |
| F02 eCO2 고민 필드의 비표준 이름 | **PASS(수정됨)** | `9-3-1-eco2.md:35-43`에서 `피부결 불규칙`을 고민 값에서 삭제하고, 비립종은 `부위: 눈꺼풀`의 증례 설명으로 옮겨 0-2 고민 이름 밖임을 명시했다. |
| F03 소프라노 지방 감소를 `볼륨`으로 역매핑 | **PASS(수정됨)** | `9-5-1-soprano-titanium.md:39-41`에서 `볼륨` 고민을 삭제하고, 지방분해·윤곽 증례는 `부위: 얼굴` 아래에 0-2 고민 이름 밖이라고 구분했다. PMID 37787104 초록의 지방 축적·재분포·lipolysis 설명과 일치한다. |

## 3. WARN

### W01 — 제네시스의 실제 기기 모드·장 분류가 미확정(R10)

- 위치: `book/09-laser/index.md:26-28`, `book/09-laser/9-2-1-genesis-toning.md:17-20`
- 무엇: 명동점 매핑은 PicoliteBlack을 가리키고 제조사 공개 사양은 200~300 ps만 제시한다. 절 제목·배경 원리는 100~3000 µs Cutera GenesisPlus라 실제 시술의 펄스 폭을 모르면 목차 적합성을 확정할 수 없다. 원고가 두 기기를 구분하고 코디 확인 필요로 남긴 것은 적절하다.
- 근거: [Picolite 제조사 사양](https://soodogroup.com/en/product/picolite/), [FDA K122493](https://www.accessdata.fda.gov/cdrh_docs/pdf12/K122493.pdf), KOS v3 매핑.
- 고칠 방향: 병원에서 실제 파장·펄스 폭·핸드피스를 확인한다. 피코초이면 9-1 통합 여부를 코디가 책 전체 검사 때 결정한다.

### W02 — 초록만 확인한 출처 32개(R02)

- 위치: 각 파일 출처 블록의 `(초록만 확인)` 32개.
- 무엇: 접근 한계 표기는 SPEC에 맞지만 효과 수치·지속·안전성의 방법과 조건은 전문으로 확인하지 못했다.
- 근거: 각 PMID 공개 초록과 SPEC-001 R02.
- 고칠 방향: 공개 전문·허가·IFU로 대체 가능한 핵심 수치와 금기를 우선 교체한다.

### W03 — 세 항의 중요 금기 완전성을 확정할 수 없음(R05·R09)

- 위치: `book/09-laser/9-1-1-picolite-black.md:102-103`, `book/09-laser/9-2-1-genesis-toning.md:73`, `book/09-laser/9-3-1-eco2.md:95-98`
- 무엇: PicoliteBlack·명동점 Genesis·eCO2의 정확한 국내 IFU/식약처 주의사항 원문이 없어 허가상 중대 금기·경고가 모두 들어갔는지 판정할 수 없다. 원고의 확인 필요 표기는 정직하다.
- 근거: 각 확인 필요 줄과 SPEC-001 R05·R09.
- 고칠 방향: 병원 모델·품목허가번호를 확보하고 식약처 `사용 시 주의사항`과 ⑦을 문장별로 대조한다.

## 4. PASS 및 회귀 확인

- R01·R11: eCO2의 textural irregularities는 FDA K244060 원문에는 있으나 폐쇄된 고민 값에서는 빠졌고, 비립종 증례는 눈꺼풀 부위 설명으로 이동했다. 소프라노 지방분해 증례도 0-2 `볼륨`과 분리됐다.
- R03: 모든 ②가 0-1의 열두 층·구조 이름만 사용한다.
- R05: IFU가 열린 AvalancheLase·Soprano Titanium·fortra의 주요 금기·중대 경고는 ⑦과 일치한다. W03의 세 항은 원문 미확보 한계를 명시했다.
- R06·R07: 평서형 개조식이며 의문문·광고 어투가 없다.
- R08: `9-1-1-photomechanical.svg`와 `9-3-1-ablation-column.svg`의 한국어 라벨·층·방향이 본문과 `img/REQUESTS.md`에 일치한다.
- R12: `9-5-compare.md`는 소프라노·포트라 본문과 일치하며 수정한 `볼륨` 역매핑을 포함하지 않는다.
- R15: 피코라이트 라인업, 단일 eCO2·Avalanche 항, 서로 다른 소프라노·포트라 항 나눔은 D4에 맞다.
- R16: 제목·hub는 baseline과 KOS v3 합집합에 맞다.
- `〔확인 필요〕`는 36곳이며 공개 자료만으로 새로 닫을 수 있는 항목은 발견하지 못했다.

## 5. 완료 조건

기계 검사 실패 0이고 3차 검수 FAIL도 0이므로 SPEC §10의 1·2단계를 통과한다. W01~W03은 코디가 사용자에게 공개할 잔존 한계이며, 코디 확인을 거치면 장 완료 조건을 충족한다.
