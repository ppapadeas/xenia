"""Ανεβάζει τον φάκελο public/ στο xenia.papadeas.gr. Τρέχει μόνο μέσα στο GitHub Actions."""
import concurrent.futures, hashlib, json, os, pathlib, time, urllib.request, urllib.error
HOST = 'https://xenia.papadeas.gr'
ROOT = pathlib.Path(__file__).resolve().parent.parent / 'public'

def call(method, url, token, data=None):
    headers = {'Authorization': 'Bearer ' + token, 'User-Agent': 'xenia-publish'}
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, data=data, method=method, headers=headers), timeout=60) as r:
                return r.read()
        except urllib.error.URLError as e:
            code = getattr(e, 'code', None)
            print(method, url.split('?')[0], code or e.reason)
            if code and code < 500 or attempt == 4: raise
            time.sleep(10)

def token():
    url = os.environ['ACTIONS_ID_TOKEN_REQUEST_URL'] + '&audience=' + HOST
    return json.loads(call('GET', url, os.environ['ACTIONS_ID_TOKEN_REQUEST_TOKEN']))['value']

files = {p.relative_to(ROOT).as_posix(): p for p in sorted(ROOT.rglob('*')) if p.is_file()}
new = {name: hashlib.sha256(p.read_bytes()).hexdigest() for name, p in files.items()}
old = set(json.loads(call('GET', HOST + '/_publish/manifest', token())).values())
todo = {h: name for name, h in new.items() if h not in old}

def send(h):
    call('PUT', f'{HOST}/_publish/file/{h}', token(), files[todo[h]].read_bytes())
    print('ανέβηκε', todo[h])

with concurrent.futures.ThreadPoolExecutor(8) as pool:
    list(pool.map(send, todo))
call('PUT', HOST + '/_publish/manifest', token(), json.dumps(new).encode())
print(len(new), 'αρχεία στη δημοσιευμένη έκδοση')
time.sleep(95)
page = call('GET', HOST + '/', '')
assert page == files['index.html'].read_bytes(), 'η δημόσια σελίδα δεν είναι η νέα έκδοση'
for name in (n for i, n in enumerate(files) if not n.startswith('photos/') or i % 20 == 0):
    assert call('GET', f'{HOST}/{name}', '') == files[name].read_bytes(), name
for name, kind in (('xenia.csv', 'text/csv; charset=utf-8'), ('xenia.kml', 'application/vnd.google-earth.kml+xml'), ('xenia.geojson', 'application/geo+json')):
    with urllib.request.urlopen(urllib.request.Request(f'{HOST}/{name}', headers={'User-Agent': 'xenia-publish'}), timeout=60) as r:
        assert (r.headers['Content-Type'], r.headers['Access-Control-Allow-Origin']) == (kind, '*'), (name, dict(r.headers))
print('η δημόσια σελίδα είναι η νέα έκδοση')
