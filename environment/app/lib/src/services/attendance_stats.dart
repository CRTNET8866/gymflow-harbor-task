import '../models/check_in.dart';

/// Read-only statistics over attendance records.
///
/// Baseline behaviour: total count and a per-class count, both derived from
/// the given list. Feature work must extend this service without changing
/// the meaning of [total] and [byClass].
class AttendanceStats {
  const AttendanceStats(this.items);

  final List<CheckIn> items;

  /// Number of records.
  int get total => items.length;

  /// Number of records for each class name.
  Map<String, int> get byClass {
    final result = <String, int>{};
    for (final item in items) {
      result[item.className] = (result[item.className] ?? 0) + 1;
    }
    return result;
  }

  /// The most recent record by date, or null when empty.
  CheckIn? get latest {
    if (items.isEmpty) {
      return null;
    }
    var best = items.first;
    for (final item in items.skip(1)) {
      if (item.date.isAfter(best.date)) {
        best = item;
      }
    }
    return best;
  }
}
