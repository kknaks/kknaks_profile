# [researcher] 해피콜 — 귀가 생성 · 진료항목 연결 · 동기화 행 수명 조사

너는 **day `researcher` 워커**다. **앞 맥락이 없다** — 아래 파일이 전부다. 먼저 역할 문서를 읽어라 (절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/roles/day/researcher/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall` (코디와 같은 트리 — 리포트 파일 1개 외에는 아무것도 만들거나 고치지 마라)
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

**코드 기준 = CENTURION_DAY `origin/dev` `1a3741e8`.** canonical `/Users/kknaks/git/CENTURION_DAY` 는 사용자 체크아웃이다 — **checkout · pull 금지.** `git -C /Users/kknaks/git/CENTURION_DAY show 1a3741e8:<경로>` · `git grep <패턴> 1a3741e8 -- <경로>` 로만 읽는다. 루트 `AGENTS.md` 를 먼저 읽어라.

## 1. SSOT — 먼저 읽을 것

- 이 브리프 §2 의 「정해진 것」 ← 사용자와 닫은 설계. **바꾸자고 제안하지 마라.** 설계에 문제가 보이면 「정할 것」에 적는다.
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/reference/2026-12-03-day-design/pages/customer/happycall.html` (+ 같은 폴더 `happycall.js` · `happycall-data.js`) — 고객관리(해피콜) 목록 시안
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/_archive/day/day-chatting/design-feedback.md` 82행~ (H1~H4) — 목록 시안 피드백
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/kos-ref/*.png` — KOS 진료항목 화면(표 칸 · 검색 콤보 다섯: 진료항목명 · 진료항목 코드 · 시술 · 약물 · 기기)

**기대는 개념**
- `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/para/areas/concept/db/usage-time-snapshot.md` — 「참조 + 그때 값」 판단 기준. 해피콜이 어느 쪽에 기대야 하는지 볼 때.

## 2. 배경 — 정해진 것 (2026-12-11 사용자)

DAY 에만 있는 기능이다(KOS 에 안 씀).

1. **설정 › 해피콜**: 목록 + [등록] · [수정] 모달. 한 해피콜 = 이름 · 주기(여러 개 · `D+n` 한 번 또는 `D+a ~ D+b 매일`) · 대상(모든 시술 / 선택한 진료항목) · 사용 여부. 진료항목은 KOS 처럼 검색 콤보(위 다섯)로 찾아 체크. 진료항목은 **FK 참조**(이름은 KOS 동기화를 따라감).
2. **귀가 → 생성 함수**: 그날 **실제로 한 시술(작업)** 의 진료항목이 어떤 해피콜 대상에 걸리면 → (방문, 해피콜, 주기)마다 해피콜 날짜 = 귀가일 + n 을 계산해 행을 **미리** 만든다. 해피콜 줄은 그날 작업 행을 **FK 로** 가리킨다(이름 복사 안 함). 적용일 이후 귀가부터만.
3. **고객관리 목록**: 고객 · 날짜로 묶어 한 줄 · 체크 하나(데이터는 해피콜별). 타입 칸 = 걸린 해피콜 이름 칩.
4. 설정을 바꿔도 이미 만든 줄은 그대로 · 해피콜을 끄면 체크 안 된 앞날 줄 지움 · 귀가를 되돌리면 체크 안 된 줄 지움.

이 설계가 **코드 위에서 서는지** 확인하는 조사다.

## 3. 계약

해당 없음(조사).

## 4. 질문 — 답할 것 (우선순위 순)

**Q1. 동기화 행 수명 (최우선)** — KOS 동기화가 아래 행을 **같은 DAY id 로 갱신**하는가, **지우고 새로 만드는가**(soft delete 포함)?
- 그날 시술 작업 행(작업 테이블 이름부터 찾아라) · `purchase_item` · `purchase_item_composition` · `treatment_item` · `treatment` · `medicine` · `machine` · 진료항목↔약물/기기 연결 행
- `external_ref` 로 맞추는 방식 · 「동기화가 부모 아래 행을 고른다」(DAY-SPEC-002 ㉔ · 0010) 주석이 실제로 무엇을 하는지
- 결론: 해피콜이 작업 행 FK 를 들면 **끊길 수 있는 경우**를 전부 표로(무엇이 · 언제 · FK 가 어떻게 되나)

**Q2. 귀가 입구 전수** — 방문이 「귀가」가 되는 **모든** 코드 경로를 grep 으로 센다(목록을 주지 않는다 — 전부 찾아라). DAY 버튼 · KOS 소켓/폴링 동기화 · 앱 · 일괄 처리 · 데모 · **귀가 되돌리기**까지.
- 경로마다: 파일:줄 · 트랜잭션 경계 · 같은 방문에 두 번 들어올 수 있는가
- 생성 함수를 꽂을 **한 자리** 후보(모든 입구가 지나는 곳이 있나) · 없으면 「정할 것」

**Q3. 방문 → 그날 한 시술 → 진료항목 경로**
- 방문에서 그날 작업을 고르는 방법 · 작업의 「실제로 했다」 상태 판별(완료/취소/진행) · 상담만 한 방문 판별
- 작업 → 진료항목: 단일 옵션 · 코스(group) 옵션 각각. 작업 행에 진료항목 id 가 직접 있나, 옵션/구성/구매를 거치나
- 기타 작업(방 배정 · 마취 등 `etc_task_type`)이 「모든 시술」 대상에 잘못 걸리지 않게 거르는 칸

**Q4. 진료항목 검색 다섯 칸 원천** — `treatment_item.title` · `code` · `treatment.name` · 약물 · 기기가 동기화로 채워지는지(코드 근거) + dev DB 실제 채움 수(DEMO 테넌트). 용량(`unit_type` · `unit_value`) · 게시 여부(`status`) 칸도. **dev DB 만 · SELECT 만** — 접속법은 역할 문서. prod 는 치지 마라.

**Q5. 목록 시안 칸 원천** — 고객 이름(한글/영문) · 방문일 · 상담실장(방문 담당자 중 직무 실장 · 총괄) · 유입 경로 · 시술명(상품 + 옵션 트리)이 어느 테이블 · 칸에서 오는지. 고객 목록(`customers`) 화면이 이미 쓰는 쿼리가 있으면 그 위치.

**Q6. 설정 화면 자리** — 설정 레일의 메뉴 · 탭 정의(`backend/day/menu.py` 등), 설정 화면 라우터 · 템플릿 위치, 「KOS 에서 받음 · 읽기 전용」 상태 표시가 있는 화면 패턴. 해피콜 설정을 넣을 자리 후보.

**Q7. 매일 도는 일** — 「적용일」·「해피콜 끄면 앞날 줄 지움」에 필요한 것만: 지금 DAY 에 정해진 시각에 도는 작업(스케줄러)이 있나 · 어디서 도나. (없으면 없음 — 만들자고 하지 마라)

## 5. allowed_paths — 이 밖은 건드리지 마라

- 리포트 **1개만 생성**: `/Users/kknaks/orca/workspaces/kknaks_profile/day-happycall/orchestration/work/day-happycall/research.md`
- 그 외 전부 read-only. CENTURION_DAY 워크트리 · 체크아웃 만들지 마라.

## 6. 진행

1. AGENTS.md · 모델(`backend/day/models/`) 읽기 → Q1 → Q2 → Q3 → Q4~Q7
2. 리포트 머리에 **결론 표**(질문 · 답 한 줄 · 설계에 주는 영향 · 근거) → 질문별 본문 → **정할 것** 목록

## 7. 범위 제약 — 하지 말 것

- 설계를 다시 짓지 마라(§2 는 닫힘). 테이블 DDL · 마이그레이션 초안 금지 — 그건 스펙 단계.
- 시안을 만들거나 고치지 마라.
- 로컬 스택 · docker 띄우지 마라. prod DB 금지.
- 키 · 토큰 · 환자 실명을 리포트에 적지 마라.

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · git ref · 문서 URL). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- Q2 는 grep 명령과 히트 수를 리포트에 남겨라(전수였다는 증거).

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_278a1e06-8770-4368-9d62-8e00da47a1df --from term_79505ca6-3cc7-4c7d-b99a-b4c96f0f8964 \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_278a1e06-8770-4368-9d62-8e00da47a1df \
  --text "[worker_done] researcher 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_278a1e06-8770-4368-9d62-8e00da47a1df --text "[질문] researcher: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
