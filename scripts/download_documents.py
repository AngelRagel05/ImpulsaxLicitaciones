"""Descarga PCAP/PPT de expedientes seleccionados del registro de candidatos."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from download import download
from pypdf import PdfReader

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('registry', type=Path)
parser.add_argument('expedientes', nargs='+')
parser.add_argument('--notice-xml', type=Path,
                    help='XML original de pliegos cuando el ATOM no contiene sus referencias')
args = parser.parse_args()
records = json.loads(args.registry.read_text(encoding='utf-8'))['candidates']
if args.notice_xml:
    selected = [r for r in records if r['expediente'] in args.expedientes]
    if len(selected) != 1:
        parser.error('--notice-xml requiere un único expediente identificado')
    root = ET.parse(args.notice_xml).getroot()
    for kind in ['LegalDocumentReference', 'TechnicalDocumentReference', 'AdditionalDocumentReference']:
        for node in root.findall('.//{*}' + kind):
            document = {'type': kind, 'name': node.findtext('./{*}ID', default=kind),
                        'url': node.findtext('.//{*}URI', default='')}
            if not document['url'] or document['name'] == 'Detalle_Licitacion':
                continue  # Referencia de navegación incluida en el XML, no un pliego.
            if document not in selected[0]['documents']:
                selected[0]['documents'].append(document)


def process(task):
    record, document = task
    key = re.sub(r'[^\w.-]', '_', record['expediente'])
    kind = document['type']
    filename = kind + '.pdf'
    if kind == 'AdditionalDocumentReference':
        filename = re.sub(r'[^\w.-]', '_', document['name'])
    path = Path('data/raw/documents') / key / filename
    try:
        if not path.exists():
            download(document['url'], path)
        if path.suffix.lower() != '.pdf':
            print(key, filename, 'descargado; sin extracción PDF', flush=True)
            return True
        reader = PdfReader(path)
        pages = [{'page': i + 1, 'text': p.extract_text()} for i, p in enumerate(reader.pages)]
        output = Path('data/text') / key / (path.stem + '.json')
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(pages, ensure_ascii=False, indent=2), encoding='utf-8')
        print(key, kind, len(pages), 'páginas', flush=True)
    except Exception as error:
        print(key, kind, type(error).__name__, str(error), flush=True)
        return False
    return True


tasks = [(r, d) for r in records if r['expediente'] in args.expedientes for d in r['documents'] if d['url']]
if not tasks:
    parser.error('No hay referencias de documentos; revisar ficha o aportar XML original con --notice-xml')
with ThreadPoolExecutor(max_workers=3) as pool:
    outcomes = list(pool.map(process, tasks))
if not all(outcomes):
    raise SystemExit(1)
