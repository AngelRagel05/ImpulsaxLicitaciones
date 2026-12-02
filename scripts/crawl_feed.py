"""Recorre enlaces next del ATOM hasta cubrir una fecha, conservando originales."""
import argparse
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse
from download import download

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('url')
parser.add_argument('--until', default='2026-11-24')
parser.add_argument('--directory', type=Path, default=Path('data/raw/feed'))
parser.add_argument('--max-pages', type=int, default=150)
args = parser.parse_args()
url = args.url
seen = set()
for index in range(args.max_pages):
    if url in seen:
        raise RuntimeError('Bucle en la paginación')
    seen.add(url)
    path = args.directory / Path(urlparse(url).path).name
    if not path.exists():
        download(url, path)
    root = ET.parse(path).getroot()
    dates = [n.text for n in root.findall('{http://www.w3.org/2005/Atom}entry/{http://www.w3.org/2005/Atom}updated') if n.text]
    print(index, path.name, min(dates, default=''), max(dates, default=''), flush=True)
    if dates and max(dates)[:10] < args.until:
        break
    links = [n.get('href') for n in root.findall('{http://www.w3.org/2005/Atom}link') if n.get('rel') == 'next']
    if not links:
        break
    url = links[0]
else:
    raise RuntimeError('Límite de páginas alcanzado: cobertura incompleta')
