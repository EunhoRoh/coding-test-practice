"""하루 한 문제 채점기

사용법 (coding_test_practice 폴더에서)
    python run.py              → 다음 문제, 오늘 복습할 문제, 연속 기록
    python run.py 3            → 알고리즘 3일차 채점
    python run.py sql 2        → SQL 2번 채점
    python run.py review       → 오늘 다시 풀 문제 목록
    python run.py reset 3      → 알고리즘 3일차 다시 풀기 (지난 풀이 보관 후 빈 파일)
    python run.py reset sql 2  → SQL 2번 다시 풀기
    python run.py pg 12906     → 프로그래머스에서 통과한 문제 기록 (이번 주 +2 등)

전부 통과해서 기록되면 GitHub로 자동 커밋·푸시합니다 (AUTO_PUSH).
"""
import csv
import datetime as dt
import hashlib
import importlib.util
import json
import re
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True

AUTO_PUSH = True          # False로 바꾸면 자동 푸시를 끕니다
ROOT = Path(__file__).resolve().parent
LOG = ROOT / 'progress.csv'
FIELDS = ['date', 'day', 'folder', 'help', 'round']
GAPS = {'y': [1, 3, 7, 30], 'n': [7, 30]}   # 복습 간격(일)
NOTES = ROOT / '오답노트.md'
PG_URL = 'https://school.programmers.co.kr/learn/courses/30/lessons/'


# ---------- 공통 ----------
def find_algo(n):
    hits = sorted(ROOT.glob(f'week*/day{n:02d}_*'))
    return hits[0] if hits else None


def find_sql(n):
    hits = sorted(ROOT.glob(f'sql/q{n:02d}_*'))
    return hits[0] if hits else None


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read_log():
    if not LOG.exists():
        return []
    with open(LOG, encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def write_row(row):
    new = not LOG.exists()
    with open(LOG, 'a', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)


def streak(rows):
    """연속 일수. 일요일은 쉬는 날이라, 일요일에 안 풀어도 연속이 끊기지 않습니다."""
    done = {dt.date.fromisoformat(r['date']) for r in rows}
    if not done:
        return 0
    first = min(done)
    d = dt.date.today()
    if d not in done:
        d -= dt.timedelta(days=1)
    count = 0
    while d >= first:
        if d in done:
            count += 1
        elif d.weekday() != 6:
            break
        d -= dt.timedelta(days=1)
    return count


def label(key):
    if key.startswith('s'):
        return f'SQL {key[1:]}번'
    if key.startswith('p'):
        return f'프로그래머스 {key[1:]}'
    return f'{key}일차'


def order(key):
    """알고리즘 → SQL → 프로그래머스 순서로 정렬"""
    return ('sp'.find(key[0]) + 1 if key[0] in 'sp' else 0, int(key.lstrip('sp')))


def due_reviews(rows):
    by_key = {}
    for r in rows:
        by_key.setdefault(r['day'], []).append(r)
    today = dt.date.today()
    due = []
    for key, rs in by_key.items():
        gaps = GAPS.get(rs[0].get('help', 'n'), GAPS['n'])
        done = len(rs) - 1
        if done >= len(gaps):
            continue
        when = dt.date.fromisoformat(rs[-1]['date']) + dt.timedelta(days=gaps[done])
        if when <= today:
            due.append((key, rs[0]['folder'], done + 2))
    return sorted(due, key=lambda x: order(x[0]))


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True, encoding='utf-8', timeout=60)


def auto_push(message):
    if not AUTO_PUSH:
        return
    if not (ROOT / '.git').exists():
        print('[GitHub] 아직 GitHub와 연결하지 않았습니다. README.md의 "처음 한 번만: 계정 확인과 연결"을 따라 해 주세요.')
        return
    try:
        git('add', '-A')
        c = git('commit', '-m', message)
        if c.returncode != 0 and 'nothing to commit' not in c.stdout + c.stderr:
            print('[GitHub] 커밋 실패:', (c.stderr or c.stdout).strip()[:200])
            return
        p = git('push')
        if p.returncode == 0:
            print(f'[GitHub] 푸시 완료: {message}')
        else:
            print('[GitHub] 푸시 실패. 인터넷 연결과 GitHub 로그인 계정(EunhoRoh)을 확인하세요:', p.stderr.strip()[:200])
    except FileNotFoundError:
        print('[GitHub] git이 설치되어 있지 않습니다.')
    except subprocess.TimeoutExpired:
        print('[GitHub] 시간이 너무 오래 걸려 멈췄습니다. 나중에 터미널에서 git push를 직접 실행해 주세요.')


def record(key, folder, title):
    rows = read_log()
    today = dt.date.today().isoformat()
    mine = [r for r in rows if r['day'] == key]
    if mine and mine[-1]['date'] == today:
        print('오늘 이미 기록했습니다.')
        return
    rnd = len(mine) + 1
    help_ = ''
    if rnd == 1:
        ans = input('힌트나 풀이를 봤나요? (y/n): ').strip().lower()
        help_ = 'y' if ans.startswith('y') else 'n'
    write_row({'date': today, 'day': key, 'folder': getattr(folder, 'name', folder), 'help': help_, 'round': rnd})
    rows = read_log()
    print(f'{rnd}회차 기록 완료. 지금까지 {len({r["day"] for r in rows})}문제, 연속 {streak(rows)}일째입니다.')
    auto_push(f'{label(key)} {title} ({rnd}회차)')


def show(text):
    s = str(text)
    return s if len(s) <= 70 else s[:67] + '...'


# ---------- 알고리즘 ----------
def grade(n):
    folder = find_algo(n)
    if folder is None:
        print(f'{n}일차 폴더가 아직 없습니다.')
        return
    sol = load(folder / 'solution.py', f'sol{n}')
    cases = load(folder / 'cases.py', f'cases{n}').CASES
    passed, total_time = 0, 0.0
    print(f'== {folder.name} ==')
    for i, (args, expected) in enumerate(cases, 1):
        t = time.perf_counter()
        try:
            got, err = sol.solution(*args), None
        except Exception as e:
            got, err = None, f'{type(e).__name__}: {e}'
        spent = time.perf_counter() - t
        total_time += spent
        ok = err is None and got == expected
        passed += ok
        print(f"[{'통과' if ok else '실패'}] 케이스 {i}  ({spent * 1000:.1f}ms)")
        if not ok:
            print(f'       입력: {show(args)}')
            print(f'       기대: {show(expected)}')
            print(f'       결과: {err or show(got)}')
    print(f'\n{passed} / {len(cases)} 통과, 합계 {total_time * 1000:.1f}ms')
    if passed == len(cases):
        title = (folder / 'problem.md').read_text(encoding='utf-8').splitlines()[0].split('. ', 1)[-1]
        record(str(n), folder, title)


# ---------- SQL ----------
def normalize(rows):
    out = []
    for r in rows:
        out.append([round(v, 6) if isinstance(v, float) else v for v in r])
    return json.dumps(out, ensure_ascii=False)


def grade_sql(n):
    folder = find_sql(n)
    if folder is None:
        print(f'SQL {n}번 폴더가 아직 없습니다.')
        return
    meta = json.loads((folder / 'check.json').read_text(encoding='utf-8'))
    query = (folder / 'answer.sql').read_text(encoding='utf-8')
    con = sqlite3.connect(':memory:')
    con.executescript((ROOT / 'sql' / 'data.sql').read_text(encoding='utf-8'))
    print(f'== {folder.name} ==')
    try:
        cur = con.execute(query)
        rows = cur.fetchall()
        cols = [d[0] for d in cur.description] if cur.description else []
    except Exception as e:
        print(f'[실패] SQL 오류: {e}')
        return
    print('내 결과 (앞 8줄):', ', '.join(cols))
    for r in rows[:8]:
        print('  ', r)
    h = hashlib.sha256(normalize(rows).encode('utf-8')).hexdigest()
    if h == meta['hash']:
        print(f'\n[통과] {len(rows)}행이 정답과 같습니다.')
        record(f's{n}', folder, meta['title'])
    else:
        print(f'\n[실패] 기대 {meta["rows"]}행 × {meta["cols"]}열, 내 결과 {len(rows)}행 × {len(cols)}열')
        if len(rows) == meta['rows'] and len(cols) == meta['cols']:
            print('       행과 열의 수는 맞습니다. 정렬 순서나 값(반올림, 조건의 경계값)을 확인하세요.')


# ---------- 복습 / 초기화 / 현황 ----------
def review():
    due = due_reviews(read_log())
    if not due:
        print('오늘 복습할 문제는 없습니다.')
        return
    print('오늘 다시 풀 문제:')
    for key, folder, rnd in due:
        if key.startswith('p'):
            print(f'  {label(key)} {folder} ({rnd}회차)  →  {PG_URL}{key[1:]} 에서 코드를 지우고 다시 풀기, 통과하면 python run.py pg {key[1:]}')
            continue
        cmd = f'reset sql {key[1:]}' if key.startswith('s') else f'reset {key}'
        print(f'  {label(key)} {folder} ({rnd}회차)  →  python run.py {cmd} 후 다시 풀기')


# ---------- 프로그래머스에서 푼 문제 ----------
def pg_title(n):
    """오답노트.md의 '프로그래머스 12906 같은 숫자는 싫어' 같은 제목에서 이름을 찾습니다."""
    if NOTES.exists():
        m = re.search(rf'프로그래머스 {n} ([^\n(|·]+)', NOTES.read_text(encoding='utf-8'))
        if m:
            return m.group(1).strip()
    return ''


def record_pg(n, title=''):
    """프로그래머스 사이트에서 통과한 문제를 기록합니다. 채점은 사이트가 했으니 여기서는 기록과 푸시만 합니다."""
    title = title or pg_title(n)
    print(f'프로그래머스 {n} {title}'.rstrip() + f'  ({PG_URL}{n})')
    record(f'p{n}', title or f'programmers_{n}', title)


def blank_args(folder):
    """빈 solution.py에 넣을 인자 이름을 찾습니다.
    풀이에 문법 오류가 있어도 동작하도록, 파일을 실행하지 않고 글자로 'def solution(...)'을 찾습니다."""
    files = [folder / 'solution.py', *sorted(folder.glob('solution_*회차.py'))]
    for f in files:
        if f.exists():
            m = re.search(r'^\s*def\s+solution\s*\(([^)]*)\)', f.read_text(encoding='utf-8'), re.M)
            if m:
                return m.group(1).strip()
    return ''


def reset(kind, n):
    folder = find_sql(n) if kind == 'sql' else find_algo(n)
    if folder is None:
        print('해당 폴더가 없습니다.')
        return
    name = 'answer.sql' if kind == 'sql' else 'solution.py'
    src = folder / name
    stem, ext = name.split('.')
    args = '' if kind == 'sql' else blank_args(folder)   # 이름을 바꾸기 전에 먼저 읽어 둡니다
    if src.exists():
        k = 1
        while (folder / f'{stem}_{k}회차.{ext}').exists():
            k += 1
        old = folder / f'{stem}_{k}회차.{ext}'
        src.rename(old)
        msg = f'지난 풀이는 {old.name}로 보관했고, {name}을 비웠습니다.'
    else:
        msg = f'{name}이 없어서 빈 파일을 새로 만들었습니다.'
    if kind == 'sql':
        src.write_text('-- 빈 파일에서 다시 풀어 보세요\nSELECT\n', encoding='utf-8')
    else:
        src.write_text(f'def solution({args}):\n    # 빈 파일에서 다시 풀어 보세요\n    answer = None\n    return answer\n', encoding='utf-8')
    print(msg)


def status():
    rows = read_log()
    keys = {r['day'] for r in rows}
    n = 1
    while str(n) in keys:
        n += 1
    s = 1
    while f's{s}' in keys:
        s += 1
    print(f'푼 문제 {len(keys)}개, 연속 {streak(rows)}일째')
    print(f'다음 알고리즘: {n}일차  →  python run.py {n}' if find_algo(n) else '준비된 알고리즘 문제를 다 풀었습니다. 다음 주 문제를 요청하세요!')
    if find_sql(s):
        print(f'다음 SQL: {s}번  →  python run.py sql {s}')
    due = due_reviews(rows)
    if due:
        print('오늘 복습: ' + ', '.join(label(k) for k, _, _ in due) + '  (python run.py review)')


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        status()
    elif a[0] == 'review':
        review()
    elif a[0] == 'reset':
        if len(a) > 2 and a[1] == 'sql':
            reset('sql', int(a[2]))
        else:
            reset('algo', int(a[1]))
    elif a[0] == 'sql':
        grade_sql(int(a[1]))
    elif a[0] == 'pg':
        if len(a) < 2 or not a[1].isdigit():
            print('사용법: python run.py pg 문제번호   (예: python run.py pg 12906)')
        else:
            record_pg(int(a[1]), ' '.join(a[2:]))
    else:
        grade(int(a[0]))
