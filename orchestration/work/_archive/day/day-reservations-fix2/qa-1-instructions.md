# [qa] 로컬 스택 headless — 사용자가 11-30 dev 에서 한 테스트를 그대로 재현 (Delivery #306 ~ #309)

너는 **day `qa` 워커**다. **앞 맥락이 없다.** 역할 문서: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/roles/day/qa/role.md`(+ 같은 폴더).

## 대상

- **로컬 스택 `http://127.0.0.1:11440`**(코디가 띄움 · 워크트리 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2` 미커밋 코드 · `--migrate --scheduler --kos-demo` · KOS DEMO 지점 연결 · DB 0033). **스택 시작 · 멈춤 · 재시작 · 코드 · 문서 수정 금지**(버그는 원인 file:line 만). 로그 `/Users/kknaks/orca/workspaces/CENTURION_DAY/day-reservations-fix2/.run/*.log`.
- 로그인 = 그 워크트리 `deploy/local.env` 의 데모 지점 계정(값 출력 · 옮기기 금지). 로컬 DB = 같은 파일 `DATABASE_URL`(스키마 `day_dev`) **SELECT 만**.
- 브라우저 = **Playwright headless Chromium**(데스크톱 폭 1440). 스크린샷 = `qa-1/` 폴더(시나리오 번호 이름).

## 기준
- 사용자 피드백 · 결정: `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/_RESUME.md` §2 피드백 표 1 ~ 19(12 제외) · 결정 표
- SPEC: `/Users/kknaks/orca/workspaces/mediness-mediness/day-reservations-fix2-spec/products/day/20-spec/`(006 ⑰ · 007 고침 10 + 보충 2 · 000 ⑥ · 002 ㉝ · 008)
- Issue 완료 조건: `gh issue view 306|307|308|309 -R MediSolveAIDev/CENTURION_DAY`
- 뱃지 모양: 같은 폴더 `d61-customer-chart-badge.png`

## KOS 쓰기 규칙
- 예약 등록 · 접수 · 단계 · 귀가 · 문진 제출은 **KOS DEMO 에 실제로 쓴다** — 이번에 **새로 만든 시험 고객**(한국어 이름 + 「(시험)」 꼬리 · 외국인은 영문 + 「(TEST)」 · 가짜 번호)과 `be-probe-1-report.md` 「만든 시험 데이터」의 **시험 고객 A 「남궁하나(시험)」**(5회권 시술권 AVAILABLE 남음)만 쓴다. **이미 있는 다른 데모 고객 · 예약(YIM KIM LING SILVIA · 윤승현 · 홍길* · 이건학 등) 건드리지 마라.**
- 끝나면 만든 예약은 귀가 완료 또는 취소로 닫는다.

## 시나리오 — 사용자 순서 그대로 (각 PASS / FAIL · 스크린샷 · 걸린 초)

**초진(외국인 신규)**
1. 예약 현황 — **30분 행**(시간 칸 30분 · 60분 예약 = 두 행 높이) · 회색 = 30분 단위 (#1)
2. 카드가 많은 칸(같은 30분에 4장 이상 있는 열 — 없으면 시험 예약으로 만들고)에서 [+] / 빈 칸 눌러 **「새 예약」 미리보기 카드**가 열 밖으로 안 넘침 · 5장 넘으면 아래 줄 (#2)
3. 예약 등록 — 새 고객 영문 이름 · **연락처 +852 고르면 국적 홍콩 자동** · 국적 비우면 버튼 꺼짐 + **빠진 칸 표시** · SNS · 유입 **본사_전략기획** 골라 등록 (#11) → 로컬 DB `external_outbox` reserve 본문 `funnel.funnel.category == "FUNNEL"`(핫픽스) · confirmed
4. 같은 고객 · 같은 시간(또는 겹치는 시간)으로 한 번 더 등록 → **409 막힘**(KOS 로 안 나감 · outbox 행 없음) (#3)
5. [접수] → **모달 · 표 카드 바로 다음 단계 모양 + `보내는 중…`** · 확인 뒤 정상 · 누름 → 화면 바뀜 초 (#8)
6. [문진 QR] 버튼이 꺼진 것처럼 안 보임(outline) (#13) → 「링크 열기」 → /q 새 탭:
   - 국가번호 **셀렉트** · 휴대폰 **자동 `-`** (#4)
   - 메신저 **왓츠앱 고르면 아이디 칸** · 「없음」 누르면 다른 답 풀림 · 다른 답 누르면 「없음」 풀림 (#5 ① ④)
   - 쪽 제목 `>>` 앞만 (#5 ②)
   - 선택지 누를 때 **화면 위로 안 튐**(누르기 전후 `scrollY` 같음) (#5 ③)
   - 건강: 질환 · 복용 약물 · 알레르기 고르고 임신/수유 「예」 → 제출
7. 예약 상세 — **건강정보 = 주황 뱃지 · 값만**(예: 고른 질환 · 약 · `임신/수유`) · 이메일 · 메신저 · 언어 · 방문 유형 · 예산 **안 보임** · 연락처 줄 = 고객 정보만 (#6 · D57) → 고객탭 「주의/불만」 **같은 뱃지** (#6)
8. 신분확인 — 초진 외국인 = [여권 스캔] 보임(스캔은 앱 몫이라 누르기만 · 띄우기 요청 생기는 데까지) (#7)
9. 상담사 · 관리실 → [상담 대기] → [시술 대기] 각각 **바로 넘어감 + `보내는 중…`** · 초 · 표 카드도 같이 (#8) — 신분 미확인이라 막히면 그 400 그대로 기록하고 로컬 DB 에 `identity_check` 를 **넣지 말고** [여권 스캔] 경로가 웹에서 닫히는 길이 없다는 것만 적어라(앱 몫)
10. 시술 현황에서 진행 → 귀가 대기 → [귀가 처리] → **이전 방문 카드**: 날짜 옆 작은 접수 시각 · 상담 · 시술 원장 **전부**(시스템 계정 안 보임) · 받은 시술 · 수납 (#9 · #17)

**재진(시험 고객 A 「남궁하나(시험)」 · 5회권)**
11. 오늘 예약 → 접수 → 시술 목록 **남은 시술권** · 회차 = 쓴 횟수 검은색 · 「오늘」 체크하면 **이번 회차 숫자만 파란색** (#16) → **표 바로 아래 [시술만 진행]** 나타남(바닥 줄에 없음) → 켜면 **오더 메모** 열림 → 상담사 칸 숨김 (#14)
12. [시술 대기] → 시술 목록 = 이번 방문 스냅샷 · 모달 닫고 다시 열어도 같은 값(미진행 ↔ 시술 전 안 바뀜) (#15)
13. 시술 대기에서 [귀가 처리](사유) → 시술 목록 **미진행 · 회차 그대로** · 이전 방문 카드 **미진행 · 귀가 사유** · 고객 시술권 **다시 읽힘**(남은 회차 복원 — DB `ticket.status` AVAILABLE · 초) (#9 · #10 · #15)
14. 같은 고객 오늘 새 예약 → 회차 = 그 전과 같음(취소된 회차 다시 씀) · 진행해서 완료 → 다음 예약에서 +1
15. 같은 토스트가 여러 번 나와도 **한 장** (#18) — 예: 시술권 체크 없이 [시술 대기] 여러 번

**그 밖**
16. /agency 시간 표 30분(에이전시 데모 계정이 로컬에 없으면 「데이터 없음」 + 서버 조회 근거)
17. 콘솔 오류 · 네트워크 4xx/5xx(의도한 409 · 400 빼고) 0
18. 마지막에 로컬 DB outbox 전체에서 `funnel.funnel.category` 가 `FUNNEL` 아닌 reserve / update 행 0

## 산출물
- 스크린샷 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/qa-1/`
- 리포트 `/Users/kknaks/orca/workspaces/kknaks_profile/day-예약/orchestration/work/day-reservations-fix2/qa-1-report.md` — 맨 위 표(시나리오 × PASS/FAIL · 스크린샷 · 초 · 비고) · FAIL 재현 절차 + 원인 file:line(보이면) · 피드백 # 별 「고쳐졌나」 한 줄 · 만든 시험 데이터(KOS id 앞 8 · 닫은 상태)

## 하지 말 것
코드 · 문서 수정 · 커밋 · 스택 건드리기 · 다른 고객 · 예약 · prod · `~/.config/day/` · 비밀값 · PII 출력(id 앞 8자).

## 완료 보고
브리프 §9 두 명령(subject 「qa 완료: 로컬 headless 재현」).
