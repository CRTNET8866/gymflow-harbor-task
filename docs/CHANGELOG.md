# Changelog

## 2026-12-29 — v1.0 task package

- Initial task package for ClawHunt problem 18724 (Flutter 移动端 · 功能开发 · 专家).
- Baseline app "GymFlow": three source layers (models / data / services / state / ui),
  seeded synthetic fixture, 9 passing baseline tests.
- `instruction.md`: describes weekly streaks, exact-match filtered history, undo,
  UI wiring, baseline behaviours to keep, and how the verifier runs.
- Reference solution: `solution/reference.patch` + `solution/solve.sh`.
- Verifier: `tests/test.sh` + `tests/cases/*.dart` (25 feature cases; 34 tests total
  with the 9 baseline tests).
- Added docs: provenance, licenses, this changelog, `tests/test_review.md`,
  `docs/run_logs/`, `docs/screenshots/`, `docs/model_attempt/`.
- Added `tests/run_mutations.py` (mutation matrix) and its results.

### Fixes during authoring

- `seed.dart`: originally a `const` list with non-const `DateTime` values — changed
  to `final`.
- `home_screen.dart`: fixed a duplicate `_` parameter and removed an unused import.
- Baseline `home_screen_test.dart`: "Yoga" appears twice in the seeded history, so the
  count assertion is `findsNWidgets(2)`; "Spin" likewise.
- `filter_test.dart`: corrected an expected id list (only `b` is in range).
- `streak_test.dart`: corrected two reference dates to 2026-12-23 so the computed
  weeks match the fixture; verified with Python `date.isocalendar()`.
