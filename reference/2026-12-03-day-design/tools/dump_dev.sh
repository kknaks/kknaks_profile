#!/usr/bin/env bash
# dev DB 표본 덤프 — 읽기 전용. 접속값은 libpq 서비스(PGSERVICE) · ~/.pgpass 에서만 읽는다.
# 사용: ssh -f -N day-db  →  PGSERVICE=day-dev tools/dump_dev.sh <출력.sql>
# 출력에는 실값이 들어 있다 — 반드시 임시 폴더에 두고 anonymize 뒤 지운다(산출물에 두지 않는다).
set -euo pipefail
out=${1:?output path}
: "${PGSERVICE:?set PGSERVICE (예: day-dev)}"
export PGOPTIONS='-c default_transaction_read_only=on'
pg_dump --data-only --no-owner --no-privileges --schema=day_dev \
  --exclude-table='day_dev.alembic_version' \
  --exclude-table='day_dev.login_session' \
  --exclude-table='day_dev.external_session' \
  --exclude-table='day_dev.agency_session' \
  --file="$out"
# PG17 pg_dump 의 PG16 에 없는 설정 줄 제거
sed -i.bak "/^SET transaction_timeout/d" "$out" && rm -f "$out.bak"
chmod 600 "$out"
