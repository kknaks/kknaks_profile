#!/usr/bin/env bash
# DAY 화면 기준판을 처음부터 다시 뜬다 — dev 표본(읽기 전용) → 가짜 → 실제 앱 → 정적 HTML → 검사.
#
#   ssh -f -N day-db                                   # dev DB 터널(로컬 15432)
#   PGSERVICE=day-dev tools/run_all.sh <코드 워크트리> <임시 폴더>
#
# 코드 워크트리는 `uv sync --frozen` 이 되어 있어야 한다. 접속값은 libpq 서비스 · ~/.pgpass 에서만 읽는다.
# 임시 폴더에 실값(덤프 · 누출 검사 목록)이 잠깐 생기고, 끝나면(실패해도) 지운다.
set -euo pipefail
CODE=$(cd "${1:?code worktree}" && pwd)
WORK=${2:?scratch dir}
SITE=$(cd "$(dirname "$0")/.." && pwd)
TOOLS="$SITE/tools"
mkdir -p "$WORK" && chmod 700 "$WORK"
WORK=$(cd "$WORK" && pwd)
RUN="$WORK/run"
rm -rf "$RUN"
PY="$CODE/.venv/bin/python"
SERVE_PID=""

cleanup() {
  if [ -n "$SERVE_PID" ] && kill -0 "$SERVE_PID" 2>/dev/null; then
    kill -TERM "$SERVE_PID"; wait "$SERVE_PID" || true
  fi
  rm -f "$WORK/dev.sql" "$WORK/leak-values.json"
}
trap cleanup EXIT

echo "[1/9] dev 덤프(읽기 전용)"
"$TOOLS/dump_dev.sh" "$WORK/dev.sql"
echo "[2/9] 누출 검사 목록(임시)"
python3 "$TOOLS/leak_values.py" --dump "$WORK/dev.sql" --code "$CODE" --out "$WORK/leak-values.json"

echo "[3/9] 격리 스택 · 복원 · 가짜로 바꾸기 · 앱 기동"
cd "$CODE"
"$PY" "$TOOLS/serve.py" --work "$RUN" --dump "$WORK/dev.sql" >"$WORK/serve.log" 2>&1 &
SERVE_PID=$!
for _ in $(seq 1 600); do
  [ -f "$RUN/run.json" ] && [ -f "$RUN/login.json" ] && break
  kill -0 "$SERVE_PID" 2>/dev/null || { tail -20 "$WORK/serve.log"; exit 1; }
  sleep 1
done
ORIGIN=$(python3 -c "import json;print(json.load(open('$RUN/run.json'))['origin'])")
for _ in $(seq 1 60); do
  curl -sf --noproxy '*' "$ORIGIN/health/live" >/dev/null && break
  sleep 1
done

cd "$CODE"
echo "[4/9] 캡처 — 날짜 그대로"
"$PY" "$TOOLS/capture.py" --work "$RUN" --out "$RUN/raw" --phase natural
rm -rf "$SITE/data" && mkdir -p "$SITE/data"
"$PY" "$TOOLS/export_data.py" --work "$RUN" --raw "$RUN/raw" --phase natural --out "$SITE/data"
python3 -I "$TOOLS/export_settings.py" --out "$SITE/data/natural"   # 설정 테이블 표본(dev SELECT · 가짜)
echo "[5/9] 날짜 밀기 → 캡처 — 시술 현황판"
SHIFT=$("$PY" "$TOOLS/shift_days.py" --work "$RUN" | python3 -c "import json,sys;print(json.load(sys.stdin)['shift_days'])")
"$PY" "$TOOLS/capture.py" --work "$RUN" --out "$RUN/raw" --phase shifted
"$PY" "$TOOLS/export_data.py" --work "$RUN" --raw "$RUN/raw" --phase shifted --out "$SITE/data"
cp "$RUN/login.json" "$WORK/login.json.check" && chmod 600 "$WORK/login.json.check"
cp "$RUN/environment.json" "$WORK/environment.json.check" && chmod 600 "$WORK/environment.json.check"

echo "[6/9] 앱 · 컨테이너 정리"
kill -TERM "$SERVE_PID"; wait "$SERVE_PID" || true; SERVE_PID=""

echo "[7/9] 정적 페이지 · 문서"
rm -rf "$SITE/pages" "$SITE/assets" "$SITE/_check"
python3 "$TOOLS/postprocess.py" --raw "$RUN/raw" --out "$SITE" --code "$CODE"
python3 - "$WORK/meta.json" "$SHIFT" "$(git -C "$CODE" rev-parse --short=8 HEAD)" <<'EOF'
import json, sys, datetime
json.dump({"shift_days": int(sys.argv[2]), "sha": sys.argv[3],
           "captured_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M KST")}, open(sys.argv[1], "w"))
EOF
python3 "$TOOLS/build_docs.py" --site "$SITE" --code "$CODE" --raw "$RUN/raw" --meta "$WORK/meta.json"

echo "[8/9] 스크린샷(정적 파일 · file://)"
"$PY" "$TOOLS/shoot_static.py" --site "$SITE" --out "$SITE/_check" \
  --pages reservations,res-detail-consultation,res-book-new,res-request-requested,board,board-chart-photos,board-toast-kos-failed,customers,chart-visit,chart-pay,agency-home,questionnaire,forbidden

echo "[9/9] 검사(링크 · 비밀값 · 실값 누출)"
python3 - "$WORK" <<'EOF'
import json, sys, pathlib
w = pathlib.Path(sys.argv[1]); d = w / "secrets-check"; d.mkdir(exist_ok=True, mode=0o700)
for n in ("login.json", "environment.json"):
    (d / n).write_text((w / f"{n}.check").read_text()); (w / f"{n}.check").unlink()
EOF
python3 "$TOOLS/check.py" --site "$SITE" --leaks "$WORK/leak-values.json" --secrets "$WORK/secrets-check" \
  >"$SITE/_check/check.json"
rm -rf "$WORK/secrets-check"
cat "$SITE/_check/check.json"
