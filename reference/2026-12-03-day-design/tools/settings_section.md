## 6. 설정 시안용 data — 설정 테이블 표본(`data/natural/`)

레일 「설정」 시안용. `tools/export_settings.py` 가 dev DB 에서 **SELECT 만**(`default_transaction_read_only=on`)으로 `hospital.json` 의 병원 범위를 떠서 가짜로 바꾼다. 모델 정본 = CENTURION_DAY `origin/dev` `91e574ee`.

- 그대로 둔 값: 구역 · 방 · 그룹 · 규칙 · 분류 · 유입 · 동의서 종류 이름, 시간 · 정원 · 요일 · 정책 · 색.
- 가짜: 병원 전화 · 주소 · 사업자번호 · 대표자 · 로고/직인/지도 URL · 외부 id · 테넌트 · 병원 코드 · 자유 텍스트 · 파일 이름.
- 이미 있던 표(`hospital` · `zone` · `room` · `reservation_group`)는 기존 행 값을 바꾸지 않고 빠진 칸 · 빠진 행만 보탠다.
- 동기화 · 갱신 시각: 각 표 `updated_at` · `hospital.menu_synced_at` · `crm_connection.connected_at` · `external_ref.synced_at` · `external_ref.external_updated_at`.

| 표 | 행 | 비고 |
|---|---|---|
| `hospital` | {hospital} | 병원 정보 칸 17개 포함 · dev 에 값이 있는 칸은 `registered_name` · `nationality` · `nursing_institution_number` 뿐(나머지 null 그대로) · 빠졌던 `company_registration_number` 칸 보충 |
| `hospital_operation_timetable` | {hospital_operation_timetable} | 요일별 운영 시간 |
| `hospital_day_off` | {hospital_day_off} | dev 에 행 없음 |
| `crm_connection` | {crm_connection} | `config` 는 SELECT 하지 않음 — 평문 `tenant_id` · `room_assign_etc_task_id` 만 가짜 · `tenant_info.hospitalCode` 가짜 |
| `zone` | {zone} |  |
| `room` | {room} | 기존 28행(화면에 나온 방) 그대로 + 나머지 13행 보탬 |
| `reservation_group` | {reservation_group} |  |
| `reservation_group_capacity` | {reservation_group_capacity} | 그룹 × 구역 정원 |
| `reservation_group_timetable` | {reservation_group_timetable} | 그룹 × 요일 |
| `reservation_group_day_off` | {reservation_group_day_off} | dev 에 행 없음 |
| `reservation_rule` | {reservation_rule} |  |
| `reservation_rule_component` | {reservation_rule_component} |  |
| `reservation_rule_event` | {reservation_rule_event} | `payload` 안 KOS id 가짜 |
| `customer_type` | {customer_type} | 수가 유형 |
| `customer_category` | {customer_category} | 고객 분류 |
| `funnel_category` | {funnel_category} | dev 에 행 없음 |
| `funnel` | {funnel} | 유입 채널 |
| `agreement_category` | {agreement_category} |  |
| `agreement_template` | {agreement_template} | 제목 앞 병원 표시 꼬리표 → `[샘플의원_본점]` · 파일 이름 가짜 · `file_key` · `sha256` 은 내보내지 않음(파일 = `assets/placeholder-photo.png` 자리표시) |
| `external_ref` | {external_ref} | 위 설정 행들의 KOS 연결 — 외부 id · 번호 가짜 · `synced_at` = 동기화 시각 |

다시 뜨기: `ssh -f -N day-db` 뒤 `PGSERVICE=day-dev python3 tools/export_settings.py --out data/natural`(`run_all.sh` 의 natural 내보내기 뒤에도 돈다). 누출 검사(`leak_values.py`)는 연결 설정 JSON 값 · 동의서 파일 이름 · 제목 꼬리표까지 본다.
