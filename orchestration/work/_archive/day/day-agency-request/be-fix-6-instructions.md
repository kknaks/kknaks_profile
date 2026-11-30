# [backend] 임시 — prod 메뉴 끄기 (사용자 11-30 · 오늘 배포 · 내일 되돌림)

같은 코드 워크트리(CENTURION_DAY/day-agency-request). 커밋 · push 금지(코디가 함). 핫픽스 — 빠르게, 바꾸는 곳 최소.
정본 = 코디 `_RESUME.md` §2 2026-11-30 줄. **스펙 개정 없음**(임시 · 내일 그대로 되돌린다).

사용자: 「배포 환경일 때는 시술현황만, 나머지 예약현황 · 고객 사이드탭은 비활성화. 개발일 때는 다 열어 줘.」 「임시 조치야 · 내일 전체 활성화」.

1. `get_settings().app_env == "prod"` 일 때만:
   - 헤더 탭 「예약 현황」 · 아이콘 줄 「고객」 = href None(글자만 — 지금 화면 없는 메뉴와 같은 모양 · `base.html` 그대로 둬도 되면 템플릿 안 고침).
   - 아이콘 줄 「현황」 href = `/board` · 로그인 뒤 이동(`routers/login.py:77` 근처) = `/board`.
   - 그 밖(dev · 로컬 · 테스트)은 지금과 똑같다.
2. 주소 직접 접근은 막지 않는다. 앱 · ext · API 안 건드림.
3. 「임시 — 2026-11-30 · 내일 되돌림」 주석을 바뀐 자리마다 한 줄(되돌릴 때 grep `임시 — prod 메뉴`).
4. 시험: prod 메뉴(href 없음 2 · 현황 /board) · dev 메뉴 그대로 · prod 로그인 뒤 /board. 관련 시험만 돌리고(전체 check.sh 는 코디), 셸 메뉴를 쓰는 곳을 **전부 grep** 해서 빠진 곳(고객 화면 header_tabs · hx-boost 등) 보고.
5. 화면 글자 새로 짓지 않는다.

리포트 = `be-fix-6-report.md`(바꾼 파일 · 되돌릴 grep 키 · 시험 결과).

```bash
orca terminal send --terminal term_47dc15ce-95b0-4f24-a74f-7a41211e1e7f \
  --text "[worker_done] backend 완료 — 임시 prod 메뉴. 상세는 인박스." --enter
```
