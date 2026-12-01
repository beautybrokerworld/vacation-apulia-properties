"""Recover client photo URLs embedded in the source pages, including lazy gallery items."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json, re, urllib.request

root = Path(__file__).resolve().parents[1]
capture_file = root / 'sources/wix-content.json'
captures = json.loads(capture_file.read_text())

def fetch(entry):
    key, record = entry
    if key in ('home', 'design'):
        return key, record
    request = urllib.request.Request(record['url'], headers={'User-Agent': 'Mozilla/5.0'})
    html = urllib.request.urlopen(request, timeout=40).read().decode()
    ids = list(dict.fromkeys(re.findall(r'68a4ad_[a-f0-9]{32}~mv2\.(?:jpg|jpeg|png)', html)))
    urls = ['https://static.wixstatic.com/media/' + image_id for image_id in ids]
    record['images'] = list(dict.fromkeys(record['images'] + urls))
    return key, record

with ThreadPoolExecutor(max_workers=4) as pool:
    captures = dict(pool.map(fetch, captures.items()))
capture_file.write_text(json.dumps(captures, ensure_ascii=False, indent=2) + '\n')
urls = list(dict.fromkeys(url for r in captures.values() if isinstance(r.get('images'), list) for url in r['images']))

def download(url):
    target = root / 'sources/original-images' / url.rsplit('/', 1)[1]
    if not target.exists():
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        target.write_bytes(urllib.request.urlopen(request, timeout=40).read())

with ThreadPoolExecutor(max_workers=6) as pool:
    list(pool.map(download, urls))
print(f'Collected {len(urls)} unique photographs across the source pages.')
