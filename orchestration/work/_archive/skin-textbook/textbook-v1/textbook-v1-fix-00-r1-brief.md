
# [author] 0 기초 장 집필 — book/00-basics/

너는 **skin-textbook `author` 워커**다. 먼저 역할 문서를 읽어라 (이 워크트리엔 없다 — 절대경로):

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/roles/skin-textbook/author/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`)

작업 워크트리: `/Users/kknaks/orca/workspaces/skin-textbook/textbook-v1`
base 브랜치: `origin/main` → 최종 PR 대상 `main` (PR 은 코디네이터가 올린다)

⚠ 같은 워크트리에서 **다른 장 집필 워커 · 빌드 워커가 병렬로** 일한다. `book/00-basics/` 밖은 읽기만 하고 고치지 마라.

## 0. 이번 작업 = 검수 고침(1 회차) — 아래 §6 의 처음 집필 단계는 이미 끝났다

- 이 장 원고는 이미 있다. **codex 검수 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/review-ch-00.md`** 를 먼저 읽는다.
- FAIL 은 전부 고친다. WARN 은 고칠 수 있으면 고치고, 못 고치면 이유를 보고에 적는다.
- 고친 사실도 출처를 실제로 열어 확인한 것만 쓴다. 확인이 안 되면 〔확인 필요〕로 남긴다(지어 넣지 않는다).
- 그림 지적이 있으면 그림 파일은 고치지 말고 `img/REQUESTS.md` 의 해당 요청을 고친 뒤 `[그림 요청] <장 폴더>: 수정 <파일 이름>` 을 코디에게 보낸다.
- 리포트가 SPEC · 결정과 어긋나는 요구를 하면 고치지 말고 보고에 「이견」으로 적는다.
- **코디 추가 지적(그림 0-1)**: 그림 파일 `img/0-1-skin-layers.svg` 가 이미 있다. 렌더를 보니 ① 「진피」 라벨이 표피 바로 아래 얇은 띠에 붙고 「유두진피 · 그물진피」 는 그 아래 띠에 따로 붙어 진피가 세 층처럼 보인다 ② 침샘(귀밑샘)이 깊은 지방 · 골막 근처 얼굴 단면 속에 그려져 실제 자리(귀 앞 · 아래, 깨물근 겉)와 다르다. 검수 F05 와 함께 REQUESTS 의 0-1 요청을 고쳐라(침샘은 별도 작은 그림으로 빼는 것도 가능). W04(그림 실파일 없음)는 그림이 생긴 뒤라 무시.
- 끝나면 `uv run scripts/check.py book/<장 폴더>` 0 실패 → worker_done(제목에 「검수 고침 1」).

## 1. SSOT — 먼저 읽을 것

- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/SPEC-001-textbook-format.md` ← 표기 · 8 칸 · 문체 · 출처 · 그림 요청 · 기계 검사의 SoT. **여기 없는 표기를 발명하지 마라.**
- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/baseline-toc.md` §2 「0 기초」 행 · §4 확인 필요 · §5 기기 사진 ← 이 장의 절 · 항 목록과 명동점 범위
- `/Users/kknaks/orca/workspaces/kknaks_profile/명동-챗/orchestration/work/textbook-v1/_RESUME.md` §2 결정(계층 기준 · 항 단위 규칙 · 출처 우선순위)
- 명동점 진료항목 원천(이 장의 진료항목 이름 · 단위 확인용 · 읽기만): `/Users/kknaks/git/clinic_chat/data/kos/myeongdong-mapping-20261120-v3.json` — `items[].hub.procedure_codes` · 제품이 baseline 의 허브 묶음(—)인 것. **가격은 교과서에 넣지 않는다.**

기대는 개념 — 해당 없음.

## 2. 배경 / 무엇을 바꾸나

사용자는 의학 비전공이다. 이 교과서로 「이 시술 설명 · 답이 맞는가」를 스스로 판단하려 한다. 그래서 **모든 줄이 출처로 확인 가능해야** 하고, 확인 못 한 것은 지어 넣지 않고 「확인 필요」로 남긴다.

이 장의 범위: 0-1 피부 층(표피 · 진피 · 피하지방 · SMAS · 근육) · 0-2 고민이 생기는 원리(주름 · 처짐 · 볼륨 · 색소 · 모공 · 흉터 · 땀) · 0-3 놓는 방식(근육 안 · 진피 얕게 여러 점 · 피하 · 골막 위) · 0-4 에너지가 조직에 닿는 방식(열 응고 · 광열 · 광기계 · 박피)

## 3. 계약 (다른 워커와 합의됨 — 이대로 소비/제공)

- 표기는 SPEC-001 그대로 — 빌드 · 기계 검사(`uv run scripts/check.py book/00-basics`)가 그 표기를 읽는다.
- 그림이 필요하면 직접 만들지 말고 `book/00-basics/img/REQUESTS.md` 에 SPEC 형식으로 요청을 적고, 코디에게 `[그림 요청] 00-basics: <개수>` 를 보낸다(§9 의 (2) 방식). 코디가 codex 그림 워커를 띄운다. 그림을 기다리지 말고 계속 쓴다.
- 기기 사진은 빌드 워커가 `assets/devices/` 에 복사해 둔다(`assets/devices/INDEX.md`). 없으면 front matter `photo: 없음`.

## 4. 먼저 읽을 핵심 파일

- SPEC-001 전체 · baseline §2 이 장 행. 다른 장은 읽지 않아도 된다(0 장 층 이름은 SPEC 이 정한 이름을 쓴다).

## 5. allowed_paths — 이 밖은 건드리지 마라

- `book/00-basics/ (그림 파일 제외 — `img/REQUESTS.md` 는 써도 된다)`

## 6. 구현 단계

1. 이 장 범위의 진료항목을 원천 JSON 에서 뽑아 항에 배정한다(부위만 다른 진료항목은 한 항). 배정표를 `book/00-basics/index.md` 끝 「명동점 진료항목」 절에 둔다(이름 · 단위만, 가격 없음).
2. 항마다 출처를 먼저 모은다 — 식약처(의약품안전나라 · 의료기기 허가) · 제조사 공식 자료 · 논문(PubMed) · 교과서. 웹 검색 · 원문 열람으로 **실제로 읽은 것만** 각주로 단다.
3. 항 파일을 SPEC 표기로 쓴다(8 칸 · 개조식 · 평서 · 의문문 0 · 줄마다 각주).
4. 장 머리 `index.md` 와 절 끝 비교표를 쓴다.
5. baseline §4 의 「?」 가 이 장에 있으면 출처로 닫는다. **원리가 목차와 다르면 고치지 말고** `[질문]` 으로 코디에게 알린다.
6. `uv run scripts/check.py book/00-basics` 0 실패까지 고친다(스크립트가 아직 없으면 SPEC §8 을 손으로 확인하고 보고에 적는다).

## 7. 범위 제약 — 하지 말 것

- 다른 장 폴더 · scripts · styles · assets 를 고치지 마라.
- 출처 없이 기억으로 쓰지 마라. 병원 광고 · 블로그를 출처로 쓰지 마라.
- 가격 · 이벤트가 · 할인을 쓰지 마라.
- 그림 파일을 직접 만들지 마라(요청만).

## 8. 검증

```
SPEC 의 기계 검사(scripts/check.py <장 폴더>) 1회 통과 — 의문문 0 · 개조식 아닌 문단 0 · 출처 없는 항목 0 · 8칸 빠짐 0. 그림이 필요하면 직접 그리지 말고 「그림 요청」을 장 폴더 img/REQUESTS.md 에 적고 코디에게 알린다. 확인 못 한 사실은 「확인 필요」로 남긴다(지어 넣지 않는다)
```

- 통과할 때까지 고친다. 못 고치면 이유와 함께 보고한다.
- 기존에 이미 깨져 있던 무관한 실패는 "무관"으로 분리해 보고한다.

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 --from <네 워커handle> \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "author(00-basics) 검수 고침 1 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 \
  --text "[worker_done] author(00-basics) 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_3cc6d983-a7fd-4e1f-afc1-860d43bde152 --text "[질문] author: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
