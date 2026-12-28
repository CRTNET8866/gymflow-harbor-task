# GymFlow — Harbor task package (Flutter feature development)

A complete, offline, deterministically verifiable benchmark task for the
ClawHunt brief **"B5 功能开发·Flutter 移动端·专家·#09711"** (problem 18724).

## What is in the box

| Customer requirement | Where it lives |
| --- | --- |
| 一道完整的「Flutter 移动端·功能开发」题 | `instruction.md`, `task.toml` |
| 任务说明 | `instruction.md` (goal, absolute paths, commands, acceptance behaviour, no fix hints) |
| 初始 workspace | `environment/app/` — runnable GymFlow app, seeded synthetic data, 9 passing baseline tests; `environment/Dockerfile` pins Flutter 3.27.3 |
| 参考解 | `solution/reference.patch` (applied by `solution/solve.sh`), `solution/SOLUTION.md` explains the change |
| verifier | `tests/test.sh` + `tests/cases/*.dart` (24 feature cases + 3 widget tests, 33 total with the 9 baseline tests) |
| 独立复核 | `tests/test_review.md` (10-point engineer checklist + fixes made) |
| 来源与授权 | `docs/provenance.md`, `docs/licenses.md` (MIT/BSD/Apache-2.0 only, no PII) |
| 实跑日志 / 截图 | `docs/run_logs/`, `docs/screenshots/` |
| 变异测试 / 等价实现 | `tests/run_mutations.py`, `docs/run_logs/mutation_matrix.md`, `second_impl.log` |

## Task at a glance

The solver receives a working Flutter 3.27 / Dart 3.6 gym-attendance app
("GymFlow": check-in form + history list) and must add:

1. `AttendanceStats.currentWeekStreak({DateTime? referenceDate})` — consecutive
   Monday-based weeks with at least one check-in.
2. `AttendanceStats.filter({String? tag, DateTime? from, DateTime? to})` — exact,
   case-sensitive tag match, inclusive calendar-day range, original order.
3. `AppState.undoLastCheckIn()` / `canUndo` — removes the most recently added record.
4. UI: History filter chips (`all`/`cardio`/`strength`/`mobility`, exact) and an
   `Undo` button disabled when nothing can be undone.

Baseline behaviour (repository API, seed, `total`/`byClass`/`latest`, baseline
tests) must keep working and the 9 baseline tests must not be edited.

## Verified locally (Windows, Flutter 3.27.3, Dart 3.6.1)

- Baseline: `flutter analyze --fatal-infos` clean; 9/9 baseline tests pass.
- Reference: 33/33 tests pass (`docs/run_logs/reference_run.log`).
- Second, differently-structured correct implementation: 33/33 pass
  (`docs/run_logs/second_impl.log`).
- Mutation matrix — each mutant FAILS: empty patch (6 failing), filter no-op
  (7 failing), hardcoded streak (7 failing), no-op undo (5 failing)
  (`docs/run_logs/mutation_results.json`).
- Screenshots are real Flutter golden renders (`docs/screenshots/*.png`).

## Applying the reference solution

In the harness, `bash solution/solve.sh` applies `solution/reference.patch` inside
`/app`. To reproduce from a clone of this repository, run from the repository root:

```
git apply --directory=environment/app solution/reference.patch
cp tests/cases/*.dart environment/app/test/_verify/
cd environment/app && flutter test
```

The repository ships `.gitattributes` (`* text=auto eol=lf`) so the patch applies
byte-for-byte on Windows checkouts as well.

## Verifier

```
bash tests/test.sh        # in the harness: GYMFLOW_ROOT=/app GYMFLOW_CASES_DIR=/tests/cases GYMFLOW_OUT_DIR=/logs/verifier
```

It runs `flutter analyze --fatal-infos`, copies `tests/cases/*.dart` into
`test/_verify/`, runs `flutter test`, guards against deleted/emptied baseline
tests, and writes `reward.txt` once followed by `reward.json`
(`{"reward": 0|1, "analyze_rc": ..., "test_rc": ..., "failing_tests": ..., "baseline_ok": ...}`).

## Environment

`environment/Dockerfile` uses `ghcr.io/cirruslabs/flutter:3.27.3` (pinned),
installs git + python3, copies `app/` to `/app`, and runs `flutter pub get` and a
warm-up test at build time into the retained pub cache. No network and no GPU at
test time. Dependencies are the Flutter SDK only (`pubspec.lock` committed).

## Provenance

All code, fixtures and tests were written for this task (WorkBuddy Agent), MIT;
`instruction.md`/`docs` CC BY 4.0. Seed data is synthetic (7 invented records).
No customer data, credentials, PII or third-party paid media.

Delivery commit: see the `main` branch HEAD of this repository.
