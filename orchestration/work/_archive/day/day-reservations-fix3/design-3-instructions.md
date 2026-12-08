# [designer] fix3 시안 — 예약 상세 「예약 정보」 두 줄 추가 (design-3)

너는 **day `designer` 워커**다. 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/roles/day/designer/rules.md`(문구 짓지 않기 · 리포트 꼴). 너는 앞 맥락이 없다 — 아래 파일이 전부다. 이번 시안은 Claude Design 이 아니라 **로컬 정적 HTML** 이다.

작업 폴더(이 밖 수정 금지): `/Users/kknaks/orca/workspaces/kknaks_profile/수정/orchestration/work/day-reservations-fix3/design/`
리포트: 같은 폴더 위 `design-1-report.md` 끝에 「## 고침 3」 절을 붙인다.

## 먼저 읽을 것

- `../design-1-report.md`(전체 — 특히 「고침 2」) · `_build.py` · `_shoot.py` · `_check.py` · `D1-after.html` ~ `D6-after.html`
- 결정: `../_RESUME.md` §2(D 표)

## 할 것 (사용자 12-08 결정 OQ-D80)

예약 상세 「예약 정보」의 **유입채널 줄 바로 아래**에 보기 전용 두 줄을 넣는다(모든 상태 장면 D1 · D2 · D3 · D4 · D5 · D6 의 after):

1. 「귀가희망시각」 — 값 꼴 `HH:MM`(가짜 값 예 `18:30`)
2. 「희망시술」 — 여러 줄 글 그대로(가짜 값 예 「울쎄라 300샷 상담 희망」)

- 라벨은 위 글자 그대로(등록 창 라벨). 줄 꼴 = 바로 위 「유입채널」 줄과 같은 부품 · 같은 간격(새 클래스 · 손 스타일 0).
- **값 없음 장면 하나**: D3(재진) after 는 두 줄 다 값 없음 = 다른 빈 줄과 같은 「—」.
- 고치는 동작 · 단추 없음.
- D2(수정 중)도 두 줄은 보기 그대로(고객 칸만 수정 중). D1 ↔ D2 모달 크기 · 줄 y 같음 다시 측정.

## 다음

1. after 장면 다시 빌드 · 1440 캡처(`shots/<번호>-after.png` 덮어씀)
2. 검증: 새 클래스 · style 속성 grep(늘어난 것 0) · D1 ↔ D2 measure 표 · 기준판 무수정
3. 리포트 「고침 3」 절

## 하지 말 것

커밋 · 아티팩트 발행 · 다른 파일 수정 · 글자 짓기(위 두 라벨과 가짜 값 외).

## 완료 보고 (둘 다)

```bash
orca orchestration send --to term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --from <네 워커handle> --type worker_done --task-id <preamble taskId> --dispatch-id <preamble dispatchId> --subject "designer 고침 3 완료" --body "<바뀐 파일 · 측정 · grep>"
orca terminal send --terminal term_75cc1c10-6e79-4dbf-a0e9-7a4092e53976 --text "[worker_done] designer 고침 3 완료 — <한 줄>" --enter
```
