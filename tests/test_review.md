# Test review (independent engineer checklist)

Reviewer stand-in: WorkBuddy Agent (the task author), checked against the
acceptance criteria of the customer brief. Date: 2026-12-29.

| # | Question | Verdict | Evidence / fix |
| --- | --- | --- | --- |
| 1 | Do the case files test the requested behaviour only through public API and rendered widgets? | PASS | `streak_test.dart`, `filter_test.dart`, `undo_test.dart` call `AttendanceStats`, `AppState`, `CheckInRepository` public members; `widget_test.dart` finds visible text and button state. No private field access (`_items` is never read by a case). |
| 2 | Is the verifier deterministic (no RNG, no wall clock)? | PASS | All dates are literal constants; `referenceDate` is always passed explicitly; seed data is committed. `currentWeekStreak` defaults to `DateTime.now()` only when the caller omits `referenceDate`, which no case does. |
| 3 | Are the negative paths covered (empty input, double undo, inactive week, no match)? | PASS | `streak_test.dart` empty + gap + inactive week; `filter_test.dart` empty + no match; `undo_test.dart` empty + undo twice; `widget_test.dart` disabled button. |
| 4 | Is the baseline regression covered? | PASS | test.sh runs the unchanged baseline tests plus the guards; `flutter analyze --fatal-infos` is required to be clean. |
| 5 | Does the verifier accept different correct implementations? | PASS | All case assertions are behavioural. A second implementation with a `List<CheckIn>` scan (instead of a `Set<DateTime>`) and a `Map<String,List<CheckIn>>` UI filter was run and passed; see `docs/run_logs/second_impl.log`. |
| 6 | Do incomplete or reward-hacking patches fail? | PASS | Mutation matrix: empty patch (6 failing), filter no-op (7 failing), hardcoded streak (7 failing), no-op undo (5 failing); deleting a baseline test is caught by test.sh's guard. See `docs/run_logs/mutation_matrix.log`. |
| 7 | Does the instruction avoid leaking the solution? | PASS | `instruction.md` states public signatures and behaviour rules only; it contains no code for the implementation. |
| 8 | Are all acceptance criteria from the customer's brief addressed? | PASS | Package catalog (AC1), reproducible environment (AC2), verifier + review (AC3), mutation/equivalence (AC4), provenance/licences (AC5) each map to files listed in `docs/`. |
| 9 | Any hidden dependency, network call, or GPU need at test time? | PASS | Only Flutter SDK packages; `flutter test` runs on the bundled `flutter_tester` (CPU); no test opens sockets. |
| 10 | Is `reward.txt`/`reward.json` written exactly once? | PASS | `tests/test.sh` writes first `reward.txt`, then `reward.json`, at the end; no other writer exists in the cases. |

## Reviewer notes and author responses

- **N1 (fixed):** Initial filter case expected `['b','e']`; `e` (2026-12-15) is outside
  the `to=2026-12-14` range. Corrected to `['b']`.
- **N2 (fixed):** Two streak cases used 2026-12-28 as reference for a fixture whose
  last active week ends 2026-12-27 (Sunday). Corrected the references to 2026-12-23.
- **N3 (fixed):** Baseline widget test counted "Boxing" which is below the fold in the
  default 800×600 test viewport; replaced with `findsNWidgets(2)` for "Spin" and
  "Yoga", both visible in the seeded list.
- **N4 (fixed):** `seed.dart` `const` list with non-const `DateTime` did not compile;
  became `final`.
