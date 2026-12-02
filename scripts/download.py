"""Descarga verificable de fuentes oficiales; no sobrescribe ficheros completos."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen


def download(url, destination):
    destination = Path(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    metadata_path = destination.with_suffix(destination.suffix + '.json')
    if destination.exists() and metadata_path.exists():
        previous = json.loads(metadata_path.read_text(encoding='utf-8'))
        with destination.open('rb') as current:
            current_hash = hashlib.file_digest(current, 'sha256').hexdigest()
        if previous.get('url') == url and previous.get('sha256') == current_hash:
            print(f'Cache verificada: {destination}', flush=True)
            return
    temporary = destination.with_suffix(destination.suffix + '.part')
    digest = hashlib.sha256()
    with urlopen(url, timeout=90) as response, temporary.open('wb') as output:
        expected = response.headers.get('Content-Length')
        size = 0
        while chunk := response.read(1024 * 1024):
            output.write(chunk)
            digest.update(chunk)
            size += len(chunk)
        if expected and size != int(expected):
            raise ValueError(f'Descarga incompleta: {size}/{expected}')
    temporary.replace(destination)
    metadata = {'url': url, 'retrieved_at': datetime.now(timezone.utc).isoformat(),
                'bytes': size, 'sha256': digest.hexdigest()}
    metadata_path.write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(metadata), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('url')
    parser.add_argument('destination')
    args = parser.parse_args()
    download(args.url, args.destination)
