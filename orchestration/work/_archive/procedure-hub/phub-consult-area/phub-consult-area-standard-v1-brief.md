# [tool_dev] 오더 메모 표준안 v1 — 표준 일곱 가지를 분석 데이터로 정한다

너는 **procedure-hub `tool_dev` 워커**다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/상담부위결정/orchestration/roles/procedure-hub/tool_dev/role.md` (+ 같은 폴더 문서들).

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/상담부위결정` (코디 워크트리 공유 · 다른 워커 없음). 커밋 · push · PR 금지.

**맥락은 파일에 있다.** 앞 판(같은 slug) 결과를 먼저 읽어라:
- `orchestration/work/phub-consult-area/analysis-report.md` — 앞 판 리포트
- `reference/2026-12-03-counseling-data/README.md` · `분석/`(스크립트 · `out/labels.json` · `out/aggregate.json` · `tree.json` · `LABEL_GUIDE.md` 등)

## 1. 목표

상담실장이 오더 · 시술 메모를 **쓰기 쉬운 구조**로 만든다. 그러려면 실장과 시술팀이 합의할 **표준**이 먼저 있어야 한다. 이번 판은 그 표준 일곱 가지를 **분석 데이터만 근거로** 처음부터 정해 **표준안 v1** 을 만든다. 결정은 사용자 몫이다 — 각 표준은 「표준안 · 근거 건수 · 합의할 것(추천 포함)」.

## 2. ⚠ 시안의 지위 — 반드시 지켜라

`reference/2026-12-03-counseling-data/자료/day-상담현황-시안.html` 은 **방향**이다: 「실장이 시술을 고르고, 얼굴 그림에 영역을 그리면(포함 · 제외 …) 시술 메모에 부위가 들어간다」. **배포되지 않은 그림이고 완성품이 아니다.**
- 시안을 **비교 기준 · 판단 근거로 쓰지 마라.** 「시안에 있다/없다」「시안 27개에 없는 새 부위」 「시안 펜은 포함 · 제외뿐이라 안 된다」 같은 말 금지. 가능/불가는 **데이터로만** 판단한다.
- 시안의 부위 좌표 · 부위 목록 · 계층 · 문구 규칙을 **가져다 쓰지 마라.** 처음부터 정한다.
- 앞 판 리포트의 「시안 27개 대조」(§2.2 시안에 없는 말 · §2.3 트리 `+` 표시 · §4-3)는 그 기준이 틀렸다(README 의 27개 목록과 비교함). 이번 산출물에서 그 대조를 쓰지 말고, `analysis-report.md` 의 해당 문장 · `+` 표시는 「시안 대조 철회 — standard-v1 참고」로 고쳐라.
- 얼굴 선 그림 `자료/얼굴그림.svg`(590 × 1060)는 **바탕 그림으로만** 쓴다.

## 3. 정할 표준 일곱 가지

| # | 표준 | 정할 것 | 근거로 쓸 것 |
|---|---|---|---|
| 1 | **표준 플로우** | 실장이 메모를 만드는 순서 · 단계마다 입력 방식(고르기 · 그리기 · 선택지 · 자유글) | 메모 안 칸 순서(앞 판 05_order) · 칸별 빈도 |
| 2 | **표준 부위** | 표준 이름 · 별칭표(현장 표기 전부 → 표준) · 계층 · **얼굴 위 영역**(좌우 따로) · 겹치는 묶음 이름(중안부 등) | labels 의 areas · raw_area_words · 앞 판 tree.json(참고) |
| 3 | **표준 펜 모드** | 포함 · 제외 · 강조(+ 조금을 둘지) · 그린 영역 → 부위 이름 만드는 규칙(상위로 묶기 · 「상위(X 제외)」 · 좌우) | include · exclude · focus · range · side 라벨 |
| 4 | **표준 요청 말(펜 밖)** | 피할 것 선택지(시술 종류별) · 원하는 결과 | avoid_result · 결과 모양 req_words |
| 5 | **표준 특이사항 항목** | 고객 주의 · 이번 방문 · 시술 준비 칸마다 **항목 · 값 꼴(O/X · 시각 · 선택지 · 자유글) · 빈 값 비율 · 항목으로 못 담는 자유글 종류와 수** | 칸 C · V · CV · R 라벨 구절 **전부를 네가 직접 읽고** 항목을 붙인다(앞 판은 머리말 · 낱말 1차 집계뿐이었다) |
| 6 | **메모 밖으로 보낼 것** | 결제 · 담당 · 상담 · 진료 기록 · 서식 → DAY 칸 · 시술팀이 실제로 봐야 하는 것은 남김 | 앞 판 칸 집계 · DAY 코드(origin/dev 읽기 전용) |
| 7 | **표준 메모 형식** | 1~6 이 모여 출력되는 메모 꼴 · 실제 메모 20개를 이 꼴로 다시 쓴 예 | 위 전부 |

### 2번 얼굴 영역 — 방법

- 각 표준 부위를 `얼굴그림.svg` 좌표계(590 × 1060)의 **다각형**으로 정의한다. 좌우가 있는 부위는 R · L 따로(「오른쪽 · 왼쪽」이 고객 기준인지는 열린 질문 — 정하지 말고 표시만).
- 상위 영역 = 하위 영역들의 합이 되게(하위가 상위를 거의 다 덮게). 형제끼리 크게 겹치지 않게. 해부학적으로 그럴듯하게(심부볼 · 앞볼 · 옆볼 · 나비존 · 팔자윗살 · 턱라인 · 이중턱 등 현장 말의 실제 위치).
- **눈으로 확인하라.** 얼굴 그림 위에 영역을 겹친 HTML/SVG 를 만들어 렌더해 스크린샷을 보고 고친다(방법은 네가 고른다 — 예: 로컬 HTML 을 headless 브라우저로 캡처). 스크린샷 파일을 `분석/v1/` 에 남긴다.
- **펜 커버리지 시험**: 라벨에서 부위 요청 구절(include · exclude · focus · range · side 가 있는 것)을 전부 모아, 「이 영역 세트 + 펜 모드로 그렸을 때 같은 뜻의 메모가 나오나」를 판정한다. 결과 = 담김 / 못 담음(이유) 건수. 목표: 못 담는 부위 요청 = 병변 자리처럼 이유 있는 것만.

### 5번 — 항목 기준

목표 「항목으로 못 담는 말」 최소화 · 남는 것은 종류와 수. 칸 경계(고객 ↔ 이번 방문)는 앞 판처럼 글로 안 갈리면 그 수를 그대로 적고 「합의할 것」으로.

## 4. 산출물

| 파일 | 내용 | 공개 |
|---|---|---|
| `orchestration/work/phub-consult-area/standard-v1.md` | 표준 1~7 · 각 표준안 · 근거 건수 · 합의할 것(추천) · 검증 | **공개 레포** — 건수 · 구조 · 부위 · 짧은 비식별 구절 · 종류명만 |
| `reference/2026-12-03-counseling-data/분석/v1/` | 스크립트 · `regions.json`(부위 → 다각형 R/L) · `areas.json`(표준 이름 · 별칭 · 계층 · 방문 수) · `items.json`(특이사항 항목 · 값 꼴 · 건수) · `pen_coverage.json` · `examples.md`(메모 20개 다시 쓰기) · 영역 스크린샷 | gitignore — 원문 가능 |
| `분석/v1/artifact-data.json` | 코디가 표준안 아티팩트(탭 1~7)를 만들 때 쓸 데이터. 표준별: 표준안 표 행 · 근거 수 · 합의할 것(+추천) · 부위는 이름 · 별칭 · 계층 · 영역 다각형 · 방문 수 | gitignore |

`analysis-report.md` 는 §2 에 적은 시안 대조 문장만 고친다.

## 5. allowed_paths

- `reference/2026-12-03-counseling-data/분석/` 아래(새 `v1/` 포함)
- `orchestration/work/phub-consult-area/standard-v1.md` · `orchestration/work/phub-consult-area/analysis-report.md`(시안 대조 문장 정정만)
- 읽기 전용: 원자료(README · csv · xlsx · 자료/) · `/Users/kknaks/git/CENTURION_DAY`(`git -C … grep/show origin/dev:` 만 — checkout · pull · fetch · 수정 금지)

## 6. 하지 말 것

- 시안을 기준으로 판단 · 대조 · 재사용(§2).
- 결정. 표준안은 v1 초안, 갈림은 「합의할 것」.
- 뜻 판단을 정규식 규칙으로(스크립트는 묶기 · 집계 · 대조 · 렌더). 뜻은 네가 읽는다. 서브에이전트로 나눠 읽어도 되나 **기준서 하나를 공유**하고 빈도 상위는 네가 다시 본다.
- 공개 문서에 고객 이름 · 질환 · 복용약 원문 · scheduleId · 방문 날짜.
- 외부 API · 키.

## 7. 검증

```
1. python3 -I 로 v1 스크립트 재실행 — 같은 결과(1회).
2. 별칭표: 라벨의 부위 말(raw_area_words) 전부가 표준 이름 하나로 가거나 「부위 아님(이유)」. 남는 것 0.
3. 영역: 모든 얼굴 표준 부위에 다각형(좌우 부위는 R · L). 스크린샷으로 눈 확인 — 파일 경로를 보고에 적는다.
4. 펜 커버리지: 부위 요청 구절 담김 / 못 담음(이유별) 수.
5. 특이사항: C · V · CV · R 구절 전부 항목 부여 100% · 항목으로 못 담는 말의 종류 · 수.
6. standard-v1.md 숫자 합이 원자료와 맞음(14,507줄 · 1,933방문).
7. git status: 변경은 standard-v1.md · analysis-report.md 뿐(분석/ 은 ignored).
8. standard-v1.md grep: 「이름 :」 · 6자리 이상 숫자 · 2026-MM-DD 0건. 「시안에 없」·「시안 27」 0건.
```

## 8. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.**

- **커밋·push·PR 하지 마라.**
- 끝나면 **아래 두 명령을 모두** 실행한다.

```bash
# (1) 인박스 적재
orca orchestration send \
  --to term_feccd4ec-8139-4284-af12-2e159cfe21c7 --from term_6a20c361-776b-4737-8761-d4f2cfcb4430 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "tool_dev 완료: 표준안 v1 <한 줄>" \
  --body "변경 파일 목록 / 요약 / 검증 결과(수치) / 미결·주의점"

# (2) 직접 주입 — 코디네이터를 깨운다
orca terminal send --terminal term_feccd4ec-8139-4284-af12-2e159cfe21c7 \
  --text "[worker_done] tool_dev 완료 — 표준안 v1 <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 (2) 방식으로 물어라:
  `orca terminal send --terminal term_feccd4ec-8139-4284-af12-2e159cfe21c7 --text "[질문] tool_dev: <질문>" --enter`
