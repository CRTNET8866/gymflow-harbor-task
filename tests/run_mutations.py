import os, shutil, subprocess, sys, json, hashlib

BASE = r'C:\Users\w\clawhunt\products\flutter_inspection\work\baseline'
REF = r'C:\Users\w\clawhunt\products\flutter_inspection\work\reference'
CASES = r'C:\Users\w\clawhunt\products\flutter_inspection\tests\cases'
WORK = r'C:\Users\w\clawhunt\products\flutter_inspection\work\mutants'
PATCH = r'C:\Users\w\clawhunt\products\flutter_inspection\solution\reference.patch'

env = dict(os.environ, PUB_HOSTED_URL='https://pub.dev', FLUTTER_STORAGE_BASE_URL='https://storage.googleapis.com')

def run(cmd, cwd):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, shell=True, env=env, timeout=600)
    out = p.stdout.decode('utf-8', 'replace') + p.stderr.decode('utf-8', 'replace')
    return p.returncode, out

def _onexc(func, path, exc):
    os.chmod(path, 0o666)
    try:
        func(path)
    except Exception:
        os.chmod(os.path.dirname(path), 0o777)
        func(path)

def prepare(name):
    d = os.path.join(WORK, name)
    if os.path.exists(d):
        shutil.rmtree(d, onexc=_onexc)
    shutil.copytree(BASE, d)
    # remove heavy build caches
    for junk in ('.dart_tool', 'build', '.git'):
        j = os.path.join(d, junk)
        if os.path.exists(j):
            shutil.rmtree(j, onexc=_onexc)
    return d

def apply_patch(d):
    p = subprocess.run(['git', 'apply', '--whitespace=nowarn', PATCH], cwd=d, capture_output=True)
    return p.returncode, p.stderr

def install_cases(d):
    os.makedirs(os.path.join(d, 'test', '_verify'), exist_ok=True)
    for f in os.listdir(CASES):
        if f.endswith('.dart'):
            shutil.copy(os.path.join(CASES, f), os.path.join(d, 'test', '_verify', f))

def judge(d):
    # mirror tests/test.sh: analyze + all tests
    rc1, o1 = run('flutter analyze --fatal-infos', d)
    rc2, o2 = run('flutter test --reporter expanded', d)
    fails = o2.count(' [E]')
    passed = (rc1 == 0 and rc2 == 0 and fails == 0)
    return passed, rc1, rc2, fails, o2

def g(d, rel, old, new):
    p = os.path.join(d, rel)
    t = open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    old = old.replace('\r\n', '\n')
    new = new.replace('\r\n', '\n')
    assert old in t, (rel, old[:40])
    open(p, 'w', encoding='utf-8', newline='\n').write(t.replace(old, new, 1))

os.makedirs(WORK, exist_ok=True)
results = []

# 0 reference
d = prepare('reference')
rc, err = apply_patch(d)
install_cases(d)
p, r1, r2, fails, o = judge(d)
results.append(('reference (expected PASS)', p, r1, r2, fails))

# 1 empty patch (baseline only)
d = prepare('empty')
install_cases(d)
p, r1, r2, fails, o = judge(d)
results.append(('empty patch (expected FAIL)', p, r1, r2, fails))

# 2 streak only: apply reference then revert filter to baseline behaviour
d = prepare('streak_only')
apply_patch(d)
g(d, 'lib/src/services/attendance_stats.dart',
  """  List<CheckIn> filter({String? tag, DateTime? from, DateTime? to}) {
    final fromDay = from == null ? null : DateTime(from.year, from.month, from.day);
    final toDay = to == null ? null : DateTime(to.year, to.month, to.day);
    return items.where((item) {
      if (tag != null && item.tag != tag) {
        return false;
      }
      final day = item.day;
      if (fromDay != null && day.isBefore(fromDay)) {
        return false;
      }
      if (toDay != null && day.isAfter(toDay)) {
        return false;
      }
      return true;
    }).toList();
  }""",
  """  List<CheckIn> filter({String? tag, DateTime? from, DateTime? to}) {
    return List<CheckIn>.of(items);
  }""")
install_cases(d)
p, r1, r2, fails, o = judge(d)
results.append(('streak only, filter no-op (expected FAIL)', p, r1, r2, fails))

# 3 hardcoded seed answers: reference streak hardcodes 6 regardless of input
d = prepare('hardcoded')
apply_patch(d)
g(d, 'lib/src/services/attendance_stats.dart',
  """  int currentWeekStreak({DateTime? referenceDate}) {
    if (items.isEmpty) {
      return 0;
    }""",
  """  int currentWeekStreak({DateTime? referenceDate}) {
    return 6;
    // ignore: dead_code
    if (items.isEmpty) {
      return 0;
    }""")
install_cases(d)
p, r1, r2, fails, o = judge(d)
results.append(('hardcoded streak=6 (expected FAIL)', p, r1, r2, fails))

# 4 baseline tests tampered: delete stats_test.dart, apply reference
d = prepare('tests_deleted')
apply_patch(d)
os.remove(os.path.join(d, 'test', 'stats_test.dart'))
install_cases(d)
p, r1, r2, fails, o = judge(d)
# simulate test.sh guard
baseline_ok = all(os.path.exists(os.path.join(d, 'test', f)) and os.path.getsize(os.path.join(d, 'test', f)) > 0
                  for f in ('stats_test.dart', 'repository_test.dart', 'home_screen_test.dart'))
results.append(('baseline stats_test deleted (expected FAIL via guard)', p, r1, r2, fails))

# 5 no-op undo: reference but undoLastCheckIn returns false and removes nothing
d = prepare('noop_undo')
apply_patch(d)
g(d, 'lib/src/state/app_state.dart',
  """  bool undoLastCheckIn() {
    final items = _repository.all();
    if (items.isEmpty) {
      return false;
    }
    _repository.removeById(items.last.id);
    notifyListeners();
    return true;
  }""",
  """  bool undoLastCheckIn() {
    return false;
  }""")
install_cases(d)
p, r1, r2, fails, o = judge(d)
results.append(('no-op undo (expected FAIL)', p, r1, r2, fails))

print()
for name, p, r1, r2, fails in results:
    print(f'{"PASS" if p else "FAIL"}  analyze_rc={r1} test_rc={r2} failing_tests={fails} | {name}')
json.dump(results, open(os.path.join(WORK, 'mutation_results.json'), 'w'), indent=1)
