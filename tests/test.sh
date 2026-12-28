#!/usr/bin/env bash
# Verifier for the GymFlow Harbor task.
# Runs the baseline suite plus tests/cases, then writes reward.json and reward.txt once.
set -uo pipefail

ROOT="${GYMFLOW_ROOT:-/app}"
CASES_DIR="${GYMFLOW_CASES_DIR:-/tests/cases}"
OUT_DIR="${GYMFLOW_OUT_DIR:-/logs/verifier}"

cd "$ROOT" || { echo "ENV_ERROR: workspace $ROOT missing"; exit 1; }

mkdir -p "$OUT_DIR"
LOG="$OUT_DIR/test.log"
: > "$LOG"

# Guard: baseline test files must still exist and be non-trivial (no deletion cheat).
baseline_ok=1
for f in test/stats_test.dart test/repository_test.dart test/home_screen_test.dart; do
  if [ ! -s "$f" ]; then
    echo "GUARD_FAIL: baseline test $f missing or empty" | tee -a "$LOG"
    baseline_ok=0
  fi
done

# Copy the black-box case files into the project's test directory.
mkdir -p test/_verify
cp "$CASES_DIR"/*.dart test/_verify/ 2>>"$LOG"

echo "== flutter analyze ==" | tee -a "$LOG"
flutter analyze --fatal-infos >>"$LOG" 2>&1
analyze_rc=$?

echo "== flutter test ==" | tee -a "$LOG"
flutter test --reporter expanded >>"$LOG" 2>&1
test_rc=$?

# Count failing tests from the log lines "Some tests failed." or "[E]".
fails=$(grep -c " \[E\]" "$LOG" || true)

total=1
passed=0
[ "$analyze_rc" -eq 0 ] && passed=$((passed + 1)) || total=$((total + 1))

if [ "$baseline_ok" -eq 1 ] && [ "$test_rc" -eq 0 ] && [ "$fails" -eq 0 ]; then
  passed=$((passed + 1))
  score=1.0
else
  total=$((total + 1))
  score=0.0
fi

echo "analyze_rc=$analyze_rc test_rc=$test_rc fails=$fails baseline_ok=$baseline_ok" >> "$LOG"
echo "$score" > "$OUT_DIR/reward.txt"
printf '{"reward": %s, "analyze_rc": %s, "test_rc": %s, "failing_tests": %s, "baseline_ok": %s}\n' \
  "$score" "$analyze_rc" "$test_rc" "$fails" "$baseline_ok" > "$OUT_DIR/reward.json"
echo "reward=$score (written once to $OUT_DIR/reward.txt and $OUT_DIR/reward.json)"
exit 0
