# [researcher] 머리를 상담내용 / 틀로 나누기 (상담단계 3)

너는 **procedure-hub `researcher` 워커**다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/상담부위결정/orchestration/roles/procedure-hub/researcher/role.md` (+ 같은 폴더 rules · skills · tools · workflow).

작업 워크트리: `/Users/kknaks/orca/workspaces/kknaks_profile/상담부위결정` · 코디와 같이 쓴다. `reference/2026-12-03-counseling-data/상담단계/` 밖은 만들거나 고치지 마라.

**이번 발주는 딱 한 가지만 한다(§6).**

## 1. 읽을 것

- `reference/2026-12-03-counseling-data/README.md`
- `orchestration/work/phub-consult-memo/_RESUME.md` §2 결정
- 상담단계 1 결과: `상담단계/머리꼬리.csv` · `cut_head_tail.py` · `_판단.py` · `_경계.csv`

## 2. 배경

상담 메모 머리에는 두 가지가 섞여 있다. 사용자가 짚었다.

- **구분선(`-----`) 위 = 상담내용**: `[상담내용]` 아래 실장이 쓰는 고민(N) · 고민:) · 시술 경험(H) · 받은시술) · 추천 · 예산 · 소제목 없는 글
- **구분선 아래 = 틀**: 이름 · ROOM NO. · 실장 · Dr · [진단기] · OUT TIME 같은 정해진 칸

상담단계 1 에서 구분선 줄을 버려 `머리꼬리.csv` 에는 이 경계가 남아 있지 않다. 원본에서 되살린다.

코디가 센 것(참고): 구분선 있는 방문 1,856 / 1,965 · 구분선 위가 빈 방문 78 · 구분선 아래 첫 줄들은 거의 전부 진단기 · 이름 · 실장 · OUT TIME.

## 3. 입력

- 원본 `원본/kos-raw/_extract/myeongdong_consult_order_memos.csv` 의 `consultationMemo`
- `상담단계/머리꼬리.csv`

## 4. allowed_paths

- `상담단계/머리꼬리.csv` — **「부분」 칸 값만** 고친다(`머리` → `상담내용` 또는 `틀`). 다른 칸 · 행 수 · 행 순서 · 원문은 그대로. `꼬리` 행은 건드리지 않는다
- 고치기 전 사본 `상담단계/머리꼬리_v1.csv` 1개 + 쓴 스크립트

## 5. 기준

- 구분선 있는 방문: 위 → `상담내용`, 아래 → `틀`
- 구분선 없는 방문(109 안팎): 읽고 판단한다. 틀 칸(이름 · ROOM · 실장 · Dr · 진단기 · OUT TIME 등 정해진 머리말) 줄은 `틀`, 실장이 쓴 상담 글은 `상담내용`. 판단 칸에 이유
- 구분선 아래(틀 쪽)에 상담 글이 끼어 있거나(예: 「*100만원 이상」 · 희망 OUT TIME 옆 메모), 위에 틀 칸이 있으면 — **위치대로 두지 말고 내용대로** 나누고 판단 칸에 이유. 이런 행이 몇 개인지 보고
- 한 행이 두 갈래에 걸치면(이어 붙인 행) 나누지 말고 판단 칸에 적고 보고만 한다
- `[상담내용]` 머리말 줄 자체는 `상담내용`

## 6. 할 일 — 이것 하나

`머리꼬리.csv` 의 머리 행 14,309개 각각의 「부분」을 `상담내용` / `틀` 로 바꾼다.

## 7. 하지 말 것

- 상담내용 안을 고민 · 이력 · 추천으로 나누기 · 세기 · 표준화 — 하지 않는다(다음 단계)
- 원문 · 행 순서 · 꼬리 행 · 수납.csv 를 바꾸지 않는다

## 8. 검증

```
질문마다 답 + 근거(파일:줄 · 테이블/컬럼 · API 응답 실물). 확인 못 한 것은 「확인 안 됨」. 결정하지 않고 「정할 것」으로 모은다
```

- 고친 뒤 파일과 `_v1` 을 비교: 행 수 · scheduleId · 순서 · 원문 · 판단(새로 쓴 것 제외) 동일, 바뀐 건 「부분」 칸뿐
- 숫자: 상담내용 행 · 틀 행 · 상담내용 있는 방문 · 틀 있는 방문 · 구분선 없는 방문 수와 처리 · 위치와 다르게 내용대로 옮긴 행 수 · 걸친 행 수
- 무작위 10 방문 원본과 대조

## 9. 완료 보고 — **문구 변경 금지**

> **⚠ 핸들은 dispatch preamble 의 값을 믿어라.** 아래 명령에 박힌 코디handle 은 **브리프 작성 시점** 값이라 오래됐을 수 있다 — 세션이 재연결되면 핸들이 바뀐다(2026-07-28·29 두 번 겪음). preamble 의 코디네이터 핸들과 아래 값이 다르면 **preamble 이 맞다.** 두 곳에 다 보내지 말고 preamble 쪽으로만 보내라.


- **커밋·push·PR 하지 마라.** 워크트리에 변경만 남긴다. 검증·PR 은 코디네이터가 한다.
- 끝나면 **아래 두 명령을 모두** 실행한다. 하나만 하면 안 된다.

```bash
# (1) 인박스 적재 — 태스크 완료 처리·영구 기록. 코디네이터를 깨우지 않는다.
orca orchestration send \
  --to term_feccd4ec-8139-4284-af12-2e159cfe21c7 --from term_412ff613-65ee-4d6a-ab26-6de3406fae5e \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "researcher 상담내용/틀 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_feccd4ec-8139-4284-af12-2e159cfe21c7 \
  --text "[worker_done] researcher 상담내용/틀 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_feccd4ec-8139-4284-af12-2e159cfe21c7 --text "[질문] researcher: <질문>" --enter`
