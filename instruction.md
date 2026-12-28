# GymFlow — weekly streaks, filters, undo

You are working on **GymFlow**, a small Flutter gym-class attendance app in `/app`.

The app currently opens a two-tab screen:

- **Check in** — enter a class name, pick one tag (`cardio`, `strength`, `mobility`), press `Log check-in`.
- **History** — a list of every stored check-in with its tag and date.

Read the existing code under `/app/lib` and the tests under `/app/test` first. The baseline is
green: `flutter analyze` reports no issues and every test in `/app/test` passes.

## Environment

- Flutter 3.27.3 / Dart 3.6.1 is installed in the image. The working copy is `/app`.
- Dependencies are already resolved and cached; run commands from `/app`.
- Commands used by the verifier:

```
cd /app
flutter pub get --offline
flutter analyze --fatal-infos
flutter test
```

There is no network access at test time and no GPU.

## What to build

Add the following behaviour without breaking anything that already works.

### 1. Weekly streak

A **week** starts on Monday at 00:00 local time and ends on Sunday at 23:59:59 local time.
A check-in belongs to the week of its calendar day.

`AttendanceStats` (in `lib/src/services/attendance_stats.dart`) must expose a new getter:

```dart
/// Number of consecutive weeks, ending with the week of [referenceDate],
/// that contain at least one check-in. `referenceDate` defaults to today.
int currentWeekStreak({DateTime? referenceDate});
```

Rules:

- A week with at least one check-in is *active*; multiple check-ins in one week count once.
- Count backwards from the week containing `referenceDate`. Stop at the first week with no
  check-in.
- If the week of `referenceDate` has no check-in, the streak is `0` (do not skip it).
- An empty list gives `0`.
- `total`, `byClass` and `latest` keep their current meaning.

### 2. Filtered history

Add a method to `AttendanceStats`:

```dart
/// All records whose tag equals [tag] exactly, when [tag] is given, and whose
/// calendar day lies between [from] and [to] inclusive (both optional and
/// compared by day, ignoring time of day). Order of [items] is preserved.
List<CheckIn> filter({String? tag, DateTime? from, DateTime? to});
```

Rules:

- `tag` is an **exact, case-sensitive** match. A record tagged `cardio` must not match the
  query `card`.
- `from` / `to` compare calendar days inclusive. Either may be omitted.
- When no argument is given, all records are returned in their original order.
- An empty list gives an empty result.

### 3. Undo

`AppState` (in `lib/src/state/app_state.dart`) must provide:

```dart
/// Removes the most recently logged check-in and returns true when one was
/// removed. Returns false when there is nothing to undo.
bool undoLastCheckIn();

/// Whether [undoLastCheckIn] would remove a record.
bool get canUndo;
```

`undoLastCheckIn` undoes only the **most recently added** record (the last one returned by
`checkIns`), not the one with the latest date. It notifies listeners when it removes a record.

### 4. UI wiring

In the **History** tab, add a row of three filter chips labelled `all`, `cardio`,
`strength`, `mobility` (the `all` chip is selected by default). Tapping a chip filters the
visible list to records with that exact tag; `all` shows every record. Add a button labelled
`Undo` on the **Check in** tab that calls `undoLastCheckIn`; it must be disabled when
`canUndo` is false.

## Existing behaviour that must keep working

- `CheckInRepository` public methods and their exceptions (`add` rejects duplicate ids,
  `removeById` returns whether something was removed).
- Seeded data: seven records, and `CheckInRepository()` starts with them.
- The log form logs a check-in for today and updates the total.
- `AttendanceStats.total`, `byClass` and `latest`.
- All tests that already exist in `/app/test` must keep passing unchanged. Do not edit them
  to make new code pass.

## How the work is judged

The verifier runs `flutter analyze --fatal-infos`, the unchanged baseline tests, and its own
tests under `tests/cases`. The verifier checks behaviour through public APIs and the rendered
widget tree only; any correct internal representation is accepted.

Deliver the modified `/app` tree (source, tests of your own are welcome in `test/`).
