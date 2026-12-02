"""Comprueba destinos locales y acceso HTTP; un bloqueo no acredita enlace roto."""
import concurrent.futures
import re
import urllib.request
from pathlib import Path


def check(url):
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(request, timeout=15) as response:
            body = response.read(2000).decode(errors='replace').lower()
            blocked = any(t in body for t in ('request rejected', 'captcha', 'access denied'))
            return f'{response.status} {"BLOQUEO" if blocked else "RESPONDE"} {url}'
    except Exception as error:
        return f'NO VERIFICADO {url} — {error}'


if __name__ == '__main__':
    urls = set()
    broken = []
    files = [Path('README.md'), *Path('docs').glob('*.md')]
    for path in files:
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
            if target.startswith(('https://', 'http://')):
                urls.add(target)
            elif not (path.parent / target.split('#')[0]).exists():
                broken.append((str(path), target))
    print('Destinos locales inexistentes:', broken, flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        for result in pool.map(check, sorted(urls)):
            print(result, flush=True)
    print('URLs externas comprobadas:', len(urls))
