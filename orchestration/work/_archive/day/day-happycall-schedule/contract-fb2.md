# 계약 — 사용자 피드백 2 (F1 ~ F6) · backend ↔ frontend 공통

원천: `user-feedback-2.md`(같은 폴더) · 와이어 F6 = https://claude.ai/artifact/SKYDDFQ3cJGhyFRgK5ppYD (로컬 사본 `/private/tmp/claude-501/-Users-kknaks-orca-workspaces-kknaks-profile-day--------/f4cf92b3-25ba-437a-bd78-e5897a8992ff/scratchpad/ws-art/work-settings-crud.html` — 노란 강조 없음 · 실제 모습).

## F6 근무 유형 CRUD (데이터 · API)
- `work_shift_type` 새 칸 두 개(0050 미배포 → **0050 에 더함 · 새 migration 금지**):
  - `is_active boolean not null default true`
  - `short_label text`(뱃지 안 문구 · 줄바꿈 = 공백 하나로 두 줄 — 지금 템플릿 `short` 표 값을 그대로 처음 값: 종일 「종일」 · 오전 반차 「오전 반차」 · 오후 반차 「오후 반차」 · 오전 복지 반차 「오전 복반」 · 오후 복지 반차 「오후 복반」 · 휴무 「휴무」 · 대체 휴무 「대휴」 · 휴가 「휴가」 · NULL 이면 이름)
- 처음 줄 순서(sort_order) = 종일 · 오전 반차 · 오후 반차 · 오전 복지 반차 · 오후 복지 반차 · **휴무 · 대체 휴무 · 휴가**(F5 · 시안 순서).
- 「구분」 = 화면 값 8개 → (group, kind):
  출근 `work`→(work, work) · 오전 반차 `half_am`→(half_am, work) · 오후 반차 `half_pm`→(half_pm, work) · 오전 복지 반차 `welfare_half_am`→(welfare_half_am, work) · 오후 복지 반차 `welfare_half_pm`→(welfare_half_pm, work) · 휴무 `day_off`→(off, day_off) · 휴가 `leave`→(off, leave) · 대체 휴무 `substitute_off`→(off, substitute_off). 뱃지 색 = group(고칠 수 없음). 출근 = off 아님(자동).
- API(JSON · CSRF · 권한 = 지금 근무 설정 쓰기와 같음 `WritableAdmin`):
  - `POST /settings/work/types/new` body `{name, category, start, end, short_label}` → 201 + 그 행. 줄 맨 끝(sort_order max+1) · is_active true.
  - `PATCH /settings/work/types/{id}` body `{name, category, start, end, short_label}` → 200 + 그 행.
  - `PUT /settings/work/types/{id}/active` body `{is_active}` → 200(누르면 바로 저장).
  - 검사: name 빔 · 같은 병원 살아 있는 같은 이름 = 409(오류 코드 이름은 backend 가 기존 꼴로) · category 8 밖 = 422 · 쉼 3종이면 start/end 무시하고 NULL 저장 · start/end = 「HH:MM」 30분 단위 또는 null.
  - 지금 `PUT /settings/work/types`(시각 · 줄 순서)는 줄 순서 끌기용으로 남김(시각 고치기는 PATCH 로).
  - 삭제 API 없음.
- 비활성 = **스케줄 등록 물감 목록에서만 빠짐**(다음 스케줄 짤 때 안 뜸). 이미 칠한 칸 · 확정본 · 조회 · 원내 현황 · 셈은 그대로. 근무 설정 표에는 계속 보임(흐리게).
- 템플릿에 박힌 `short` 표 · `grp` 표는 지움 → `short_label` · group 에서.

## F2 원내 현황 출근 인원(사이드 「직원 현황」) 묶음
- 지금 = KOS 직무 묶음(서버 순서). → **팀 다섯 순서 원장 | 상담실장 | 코디 | 간호 | 관리**(`staff.team` doctor · counselor · coordinator · nurse · skin · 묶음 이름 글자 = 이것 그대로). 팀 없는 직원 = 지금 규칙 그대로(확정된 달은 안 보임 · 확정 안 된 달에 팀 없는 직원이 보이면 맨 끝 묶음 없이 — backend 가 지금 규칙 확인 후 리포트).
- 직원마다 `team` · `badge`(스케줄 상세와 같은 `presentation/schedule.badge(rank, role_name)` — 팀장 · 부팀장 · 대표원장 · 총괄원장 · 총괄실장 · 없으면 null)를 화면 데이터로 준다(backend). 이름 옆 뱃지 = `day-badge --solid --gray`(스케줄 상세와 같은 꼴) 그리기(frontend).
- 묶음 안 순서 = 직급(대표 · 총괄 · 팀장 · 부팀장 · 팀원) → 이름(스케줄 명단과 같은 규칙 `policies/schedule.py`).
