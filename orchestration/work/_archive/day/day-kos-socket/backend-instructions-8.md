# backend 추가 지시 8 — 수정 후 실측 스크립트 (사용자 2026-12-08 「너가 1번으로 진행해」)

WP0~3 코드로 코디 로컬 스택이 **이미 떠 있다**(이 워크트리 `.run/` · `http://127.0.0.1:11240` · api/worker/scheduler/listener · KOS DEMO 지점). **스택을 끄거나 재시작하지 마라 — HTTP 요청만 보낸다.**

## 할 일

1. 로그인: `~/.config/day/dev-login.local.json` 의 email/password(DEMO 테스트 직원 계정 · **값 출력 · 로그 · 리포트 금지**)로 로컬 `POST /login` (CSRF · 병원 선택 · `/login/device` 흐름은 `backend/day/routers/login.py` 대로). 기기 제한에 걸리면 **남의 세션을 해제하지 말고** 멈추고 [질문].
2. 시나리오 스크립트(scratchpad · 레포에 남기지 않음 · Python `-I`): 오늘 DEMO 지점 방문 중 **테스트 고객 4명**을 골라(새로 예약해도 됨 — `POST /reservations`) 사람이 하듯 아래를 **두 환자씩 번갈아** 보낸다. 각 요청은 응답이 오면 바로 다음(사람 속도 0.3~0.5초 간격):
   접수 → 상담 대기 → 빠른 시작(원장·담당) → 원장 호출 → 호출 수락 → 시술 완료(여러 줄 연달아) → 점유 이동 → 복귀 → 귀가 대기
   409(앞 변경 반영 중)는 그대로 기록하고 0.3초 뒤 다시 시도(최대 10번) — 재시도 횟수와 총 대기도 기록.
3. 결과(요청마다): 버튼 · 엔드포인트 · 요청 보낸 시각 · 응답 시각 · 총 ms · 상태 코드 · 409 재시도 수 + WP0 계측 로그에서 같은 요청/쓰기의 단계별 ms(KOS 쓰기 · 확인 · 잠금 대기 · 회차 대기 · write result wait).
4. CSV 두 개를 `/Users/kknaks/orca/workspaces/kknaks_profile/코스소켓/orchestration/work/day-kos-socket/measure-after/` 에: `requests.csv`(위 3) · `stages.csv`(단계별). 개인정보(고객 이름 · 전화 · 직원 실명) 없이 id 앞 8자만.
5. 요약: 버튼별 중간값/최대 · 1초 넘은 건과 그 단계 원인 · SPEC 목표(중간값 1초 · 최대 1.5초) 통과 여부.

KOS commands 는 DEMO 지점 테스트 고객에만. 명동점 금지. 끝나면 [worker_done] terminal send.
