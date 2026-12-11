# [fix] 조사 — KOS 고객 「특이사항」이 DAY 예약 모달에 안 뜬다 (dev · JANG CHAN)

너는 **day `fix` 워커**다. **너는 앞 맥락이 없다.** 먼저 역할 문서를 읽어라:

- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/roles/day/fix/role.md` (+ 같은 폴더 `rules.md` · `skills.md` · `tools.md` · `workflow.md`) — 서버 · DB 접속 방법은 여기

작업 워크트리(코디 트리 · 리포트만 씀): `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix`
코드(읽기만 · 다른 워커가 수정 중 — **파일 수정 금지 · `git show 7d00fdd5:<경로>` 로 읽어라**): `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-room-memo-fix1`

## 1. 증상 (사용자 2026-12-10 스크린샷)

- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/shot-kos-customer-notes.png` — KOS(app.kos-solution.com · KOS 데모 지점) 고객 상세 「JANG CHAN」 · **특이사항 = `asdfsadafdasfdsa`** 저장됨
- `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/shot-day-modal-no-notes.png` — DAY dev(day-dev.medisolveai.com) 예약 현황 → JANG CHAN 「귀가 완료」 모달(2026-12-10 16:00 예약) · 건강정보 아래 **「특이사항」 줄이 없다**
- DAY 템플릿 `backend/day/templates/partials/reservations_detail.html:229` = `{% if cu.notes %}특이사항{% endif %}` · 값 = `customer.customer_notes` ← `emr/kos/mapper.py:338` `text(row.get("memo"))`(일정 안 `visitor`). HAR 에서 KOS 조회 응답에 `"memo"` 칸이 있는 것은 확인됨.

## 2. 질문 — 원문 먼저(추측 금지)

1. dev DB 에서 이 고객(이름 JANG CHAN · 그 지점)의 `customer.customer_notes` · `legacy_notes` · `updated_at` 값. 고객 행이 여럿이면 전부.
2. KOS 원문: 그 고객의 KOS 응답(일정 `visitor` · 고객 상세 조회)에 특이사항이 **어느 칸**으로 오나(`memo` 인가 다른 칸인가). 읽기 조회만 · DAY 가 쓰는 같은 경로 · 브라우저 UA. 쓰기 호출 금지.
3. DAY 동기화가 `customer_notes` 를 **언제 쓰고 언제 안 쓰나** — 고객 만들 때만인지, 갱신 때도인지(`emr/sync_tables.py:291` · `emr/sync_schedule_customers.py:58` 등 경로 전부 grep). 귀가 완료 방문 · 오늘 날짜 방문이 그 경로를 타나.
4. 결론: 원인 한 줄(확인됨/추정) · 고칠 후보(파일:줄) · 다른 고객에도 같은 증상인지(dev DB 에서 `customer_notes` 가 채워진 고객 수 · 0 이면 그 자체가 단서).

## 5. allowed_paths

- read-only · DB 는 SELECT 만 · 리포트 1개 `/Users/kknaks/orca/workspaces/kknaks_profile/hot-fix/orchestration/work/day-room-memo-fix1/fix-1-report.md`

## 7. 범위 제약

- 코드 · 설정 · DB 수정 금지. KOS 쓰기 금지. 로컬 스택 띄우지 마라. prod 보지 않는다(dev 만).

## 8. 검증

```
원인 한 줄(확인됨/추정) + 타임라인(KST) + 근거(로그 쿼리 · 결과 요약 · 파일:줄). 같은 시각 dev · prod · DB 를 함께 봤는지. 확인 못 한 것은 「확인 안 됨」 · 결정은 「정할 것」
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
  --to term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --from term_36eadb4b-a87b-4a14-9e99-eb92bc08658c \
  --type worker_done \
  --task-id <이 태스크의 taskId — dispatch 로 받은 context 에 들어 있다> \
  --dispatch-id <이 태스크의 dispatchId — dispatch 로 받은 context 에 들어 있다> \
  --subject "fix 완료: <한 줄>" \
  --body "변경 파일 목록 / 구현 요약 / 검증 결과(수치) / 계약 준수 / 미결·주의점"

# (2) 직접 주입 — 코디네이터 세션에 유저 메시지로 꽂혀 자동으로 깨운다.
orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 \
  --text "[worker_done] fix 완료 — <한 줄 요약>. 상세는 인박스." --enter
```

- 막히면 30분 이상 혼자 헤매지 말고 같은 (2) 방식으로 물어라:
  `orca terminal send --terminal term_5516afc8-a2f1-446e-afc0-14af2c1f8c94 --text "[질문] fix: <질문>" --enter`
  (`orca orchestration ask` 는 채널이 닫혀 답이 안 닿는 경우가 많다.)
