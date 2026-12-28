# GymFlow task — solver report (reference solution)

## What changed

1. `lib/src/services/attendance_stats.dart`
   - Added `currentWeekStreak({DateTime? referenceDate})`: collects the Monday-based
     week start of every record into a set, then walks backwards from the week of
     `referenceDate` until a week is missing. Empty input and inactive reference
     week both return `0`.
   - Added `filter({String? tag, DateTime? from, DateTime? to})`: exact,
     case-sensitive tag match; inclusive calendar-day bounds; original order kept.

2. `lib/src/state/app_state.dart`
   - Added `canUndo` and `undoLastCheckIn()`, which removes the **last inserted**
     record (not the greatest date) and notifies listeners; returns false when empty.

3. `lib/src/ui/home_screen.dart`
   - History tab: `all` / `cardio` / `strength` / `mobility` filter chips, exact match.
   - Check-in tab: `Undo` button, disabled while `canUndo` is false.

## Baseline behaviours kept

- `CheckInRepository` API and duplicate-id error.
- Seed data (7 records), `total`, `byClass`, `latest`.
- All baseline tests unchanged and green.

## How the reference was verified

```
flutter analyze --fatal-infos   # No issues found
flutter test                    # 33 tests, all passed (baseline + tests/cases)
```

The verifier's own case files were left out of the reference patch on purpose:
they are copied in at judging time from `tests/cases/`.
