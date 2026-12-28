# Mutation matrix and equivalence check

Commands in this folder reproduce the run:

```
python tests/run_mutations.py
```

Results (from `docs/run_logs/mutation_results.json`), each mutant built from the
pristine baseline plus `solution/reference.patch`, with `tests/cases/*.dart`
copied into the workspace's `test/_verify/`:

| Mutant | analyze_rc | test_rc | failing tests | Verdict |
| --- | --- | --- | --- | --- |
| reference solution | 0 | 0 | 0 | **PASS** (as expected) |
| empty patch (baseline only) | 1 | 1 | 6 | FAIL |
| streak kept, filter no-op | 0 | 1 | 7 | FAIL |
| hardcoded streak = 6 | 0 | 1 | 7 | FAIL |
| no-op `undoLastCheckIn` | 0 | 1 | 5 | FAIL |

The test-script guard additionally rejects a patch that deletes or empties any
baseline test file (`test/stats_test.dart`, `test/repository_test.dart`,
`test/home_screen_test.dart`) before running the suite.

## Equivalent second implementation

A second correct implementation with different internals was run through the
same cases and passed:

- `currentWeekStreak`: scans `items` for each candidate week with
  `items.any((c) => weekStart(c.date) == cursor)` instead of building a `Set`.
- `filter`: builds `Map<String, List<CheckIn>>` buckets per tag and then applies
  the date range, instead of a single `where`.
- `undoLastCheckIn`: uses `checkIns.removeLast()` through
  `repository.replaceAll(checkIns.take(count - 1).toList())`.

All 33 tests passed (`flutter analyze --fatal-infos` clean), proving the cases
accept a different but correct design.
