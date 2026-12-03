# [tool_dev] 메모 항목을 「상품 | 메모」로 나누기 — 원문 그대로

너는 procedure-hub `tool_dev` 워커다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/상담부위결정/orchestration/roles/procedure-hub/tool_dev/role.md`.
워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/상담부위결정`. 커밋 · push · PR 금지.

**앞 판 결과물(standard-v1 · analysis-report · 분석/ · 분석/v1/)은 쓰지 마라.** 시술명 부위와 메모 부위를 섞어 세서 무효다. 이번 일은 아래 파일 하나에서 시작한다.

## 입력

`reference/2026-12-03-counseling-data/단계/메모_항목.csv` (gitignore)
- 15,193행. 칸: `scheduleId · 방문일 · 메모(상담/오더) · 번호 · 원본 · 번호 지운 원본`
- 한 행 = 상담 · 오더 메모의 번호 항목 하나(0. 1. 2. …). 「번호 지운 원본」 고유값 4,974종.

## 할 일

각 행의 「번호 지운 원본」을 **상품** 과 **메모** 로 나눈다. **원문 글자를 고치지 않는다** — 원문에서 잘라 낸 조각 그대로.

- **상품** = 그 줄에서 상품(시술)을 가리키는 부분. 상품표 · 허브에 있는 말이면 **부위가 들어 있어도 상품**이다(「제오민 이마 미간 자갈턱 보톡스」 전체가 상품, 메모 없음). 양(600샷 · 2cc · 50u · 6분)과 상품 앞뒤 태그(E · 첫) · 첫방문 · sv · 국산 · 제품명 · 톡신 브랜드)도 상품 쪽.
- **메모** = 상품 말고 실장이 덧붙인 말 전부(부위 요청 · 주의 · 특이사항 · 기타). 메모 안을 더 나누지 않는다(다음 단계).
- 한 줄에 상품 조각 · 메모 조각이 섞여 있으면(「주름보톡스 앨러간 ( 이마-눈무겁지 않게, 미간)」 → 상품 「주름보톡스 앨러간」「이마」「미간」 · 메모 「눈무겁지 않게」) 조각을 원문 순서대로 ` / ` 로 이어 적는다.
- 0번 줄(자가세안 · 클렌징)처럼 상품이 아닌 줄은 상품 빈칸 · 메모에 원문.
- **확인**: 상품 조각 + 메모 조각을 원문에서 지우면 공백 · 괄호 · 구두점만 남아야 한다.

### 상품 판단 근거 (뜻은 네가 읽고 판단 — 정규식으로 뜻을 정하지 마라)

1. **명동점 KOS 상품표**: `reference/2026-12-03-counseling-data/원본/myeongdong-mapping-20261120-v3.json` → `products[].title · options[].title` (150 상품). 상품마다 어느 상품 · 옵션인지 붙인다.
2. **그 방문에 실제 결제된 시술**: `reference/2026-12-03-counseling-data/원본/kos-raw/<수집분>/raw/` 의 `getScheduleDetail` 등(scheduleId 로 찾는다). 방문 안에서 고르면 가장 확실하다. 연결이 안 되는 방문은 상품표만으로.
3. **Procedure Hub gold (stg, 인증 없음 · GET)**: `https://api-stg-csp.medisolveai.com/procedure-hub/gold/resolve?tables=procedure,product,site&limit=500` (next_cursor 로 끝까지) 를 한 번 받아 캐시. 상품표에 없는 표기(약어 · 브랜드 · 오타) 맞출 때. 설명서 `para/projects/company/procedure-hub/gold-api-guide.md`.

고유값 4,974종을 묶어 읽어라. 서브에이전트로 나눠도 되나 **기준서 하나를 공유**하고 빈도 상위는 네가 다시 본다.

## 산출

1. 같은 파일 `단계/메모_항목.csv` 에 칸을 **덧붙인다**(기존 칸 · 행 순서 그대로):
   `상품` · `메모(분리)` · `상품표 옵션`(option_key + title, 여럿이면 ` / `, 못 찾으면 빈칸) · `근거`(결제 / 상품표 / 허브 / 판단) · `애매`(O 면 이유 한 줄)
2. `orchestration/work/phub-consult-area/split-report.md` (공개 레포 — **건수만**, 원문 인용 금지): 행 수 · 상품 있음 / 없음 · 메모 있음 / 없음 · 상품표 옵션 매칭률 · 근거별 수 · 애매 수와 이유 종류 · 결제 데이터 연결된 방문 수.
3. 애매 목록(원문 포함)은 `단계/split-애매.csv` 에. 사람이 볼 것만 빈도순 50건 안쪽.

## 검증

- 15,193행 전부 칸 채움(빈칸도 값) · 행 수 · 순서 그대로.
- 조각 검사: 모든 행에서 상품 + 메모 조각을 원문에서 지우면 공백 · 괄호 · 구두점만 남음 — 위반 0.
- 무작위 50행을 네가 다시 읽어 맞는지 → 틀린 수를 보고.
- git status: 변경은 split-report.md 뿐(단계/ 는 ignored).

## 완료 보고 — 두 명령 모두

```bash
orca orchestration send --to term_feccd4ec-8139-4284-af12-2e159cfe21c7 --from term_78a9921e-94db-4a34-907f-ebda6ea6ac99 \
  --type worker_done --task-id <taskId — preamble> --dispatch-id <dispatchId — preamble> \
  --subject "tool_dev 완료: 상품 | 메모 분리" --body "변경 파일 / 수치 / 검증 / 애매"
orca terminal send --terminal term_feccd4ec-8139-4284-af12-2e159cfe21c7 --text "[worker_done] tool_dev 완료 — 상품 | 메모 분리 <한 줄>. 상세는 인박스." --enter
```
막히면 `orca terminal send --terminal term_feccd4ec-8139-4284-af12-2e159cfe21c7 --text "[질문] tool_dev: <질문>" --enter`. preamble 핸들이 다르면 preamble 이 맞다.
