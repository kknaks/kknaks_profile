# fix 조사 리포트 검토 반영

기존 조사 완료를 수령했다. 새 조사 없이 기존 리포트 문구만 고친다.
대상: orchestration/work/day-bug-fix/research-4-pg-daily-writes.md 1개만 수정.
읽을 역할: orchestration/roles/day/fix/role.md 및 rules.md.

1. C·C9 및 한줄 결론의 쿼리/내부작업 전부 배제·확인됨(반증)·Azure 지원만 가능은 근거보다 강하다. 로그 임계값/보존 한계가 있어 원인과 일치하는 증거 못 찾음으로 완화. 후보 표에도 관측 범위에서 근거 없음과 완전 배제를 구분.
2. C9는 Azure 관리 작업 가능성, E는 캐시 축출 가설이며 인과관계 미확정. 메모리 증가의 주체/쓰기 유발 관계 미확정. archive 실패가 원인이 아닌 결과라는 표현도 추정으로.
3. write 최대는 평소보다 3~5배 증가하므로 쓰기가 안 오른다로 요약하지 말 것. 동시 증가 확인, 원인 미확정.
4. §5 실제 구독ID·리소스명 하드코딩 대신 ~/.config/day/infra.json의 resource_group 및 db.host에서 az show로 ID 획득하는 재조회 방식으로 수정. 기존 조사 값은 보존.
5. 23/31일과 본문 매일 표현의 불일치 수정. 12/09부터 16시대 이동 명시.

설정·DB·코드 수정 금지. 커밋/push 금지. 수치 재조회 불필요. 리포트 문구만 검토해 고친 뒤 현재 dispatch preamble worker_done 명령으로 새 ID를 사용해 완료 보고. 과거 ID 재사용 금지.
