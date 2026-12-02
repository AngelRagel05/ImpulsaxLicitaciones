"""Contrasta Cataluña, Euskadi y TED mediante sus APIs oficiales de solo lectura."""
import argparse
import hashlib
import json
import math
import ssl
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from candidates import TERMS, normalize


def fetch(url, path, body=None):
    """Cada ejecución usa una carpeta de captura distinta; conserva petición y huella."""
    request = Request(url, data=json.dumps(body).encode() if body else None,
                      headers={'Content-Type': 'application/json'})
    # En Windows incorpora los certificados del sistema sin desactivar TLS.
    context = ssl.create_default_context()
    with urlopen(request, timeout=60, context=context) as response:
        content = response.read()
    result = json.loads(content)  # No aceptar HTML de error ni respuestas vacías.
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)
    path.with_suffix(path.suffix + '.meta.json').write_text(json.dumps({
        'url': url, 'request_body': body, 'retrieved_at': datetime.now(timezone.utc).isoformat(),
        'sha256': hashlib.sha256(content).hexdigest(), 'bytes': len(content)
    }, ensure_ascii=False, indent=2), encoding='utf-8')
    return result


def catalunya(day, folder, through=None):
    through = through or day
    if through < day:
        raise ValueError('La fecha final no puede ser anterior a la inicial')
    query = {'$where': f"data_publicacio_anunci between '{day}T00:00:00' and '{through}T23:59:59'",
             '$limit': 50000}
    rows = fetch('https://analisi.transparenciacatalunya.cat/resource/ybgg-dgi6.json?' + urlencode(query),
                 folder / 'catalunya.json')
    if len(rows) >= query['$limit']:
        raise ValueError('Cataluña requiere paginación: no declarar cobertura completa')
    return rows


def euskadi(day, folder):
    # La API admite límites de fecha inclusivos; filtrar explícitamente después.
    params = {'publication-date.gt': (day - timedelta(days=1)).isoformat(),
              'publication-date.lt': (day + timedelta(days=1)).isoformat(),
              'itemsOfPage': 50, 'currentPage': 1}
    url = 'https://api.euskadi.eus/procurements/contracting-notices?'
    first = fetch(url + urlencode(params), folder / 'euskadi_1.json')
    rows = list(first['items'])
    for page in range(2, first['totalPages'] + 1):
        params['currentPage'] = page
        rows.extend(fetch(url + urlencode(params), folder / f'euskadi_{page}.json')['items'])
    if len(rows) != first['totalItems'] or len({r['id'] for r in rows}) != len(rows):
        raise ValueError('Paginación vasca incompleta o inestable: repetir captura')
    return [r for r in rows if r.get('firstPublicationDate') == day.isoformat()]


def ted(day, folder):
    body = {'query': f'PD={day:%Y%m%d} AND CY=ESP', 'page': 1, 'limit': 250, 'scope': 'ALL',
            'fields': ['publication-number', 'notice-type', 'title-proc', 'classification-cpv',
                       'estimated-value-proc', 'estimated-value-lot', 'internal-identifier-proc']}
    url = 'https://api.ted.europa.eu/v3/notices/search'
    first = fetch(url, folder / 'ted_1.json', body)
    rows = list(first['notices'])
    for page in range(2, math.ceil(first['totalNoticeCount'] / body['limit']) + 1):
        body['page'] = page
        result = fetch(url, folder / f'ted_{page}.json', body)
        if result.get('timedOut'):
            raise ValueError(f'TED: timeout en página {page}')
        rows.extend(result['notices'])
    if first.get('timedOut') or len(rows) != first['totalNoticeCount']:
        raise ValueError('TED incompleto: comprobar paginación o timeout')
    if len({r['publication-number'] for r in rows}) != len(rows):
        raise ValueError('TED contiene duplicados: repetir captura')
    return rows


def andalucia(day, folder):
    # Consultar una ventana y después leer CONTNOT: fechaPublicacion es actualización.
    # Estructura de filtros usada por el propio frontal público de SIREC.
    start = datetime.combine(day, datetime.min.time()).isoformat() + '+0100'
    end = datetime.now(timezone.utc).isoformat()
    body = {'query': {'bool': {'must': [[{'range': {'fechaPublicacion': {
        'gte': start, 'lte': end}}}]], 'must_not': [], 'should': []}},
        'size': 1000, 'from': 0, 'track_total_hits': True,
        'sort': [{'fechaPublicacion': {'order': 'desc'}}]}
    url = ('https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/'
           'pdc-front-publico/elastic/sirec_pdc_expedientes/_search?pretty')
    rows = []
    page = 0
    while True:
        body['from'] = page * body['size']
        result = fetch(url, folder / f'andalucia_{page}.json', body)['hits']
        total = result['total']['value']
        if total > 20000:
            raise ValueError('Ventana demasiado amplia o filtro no aplicado')
        rows.extend(h['_source'] for h in result['hits'])
        if len(rows) >= total:
            break
        if not result['hits']:
            raise ValueError('Andalucía: página vacía antes de completar la consulta')
        page += 1
    if len({r['idExpediente'] for r in rows}) != total:
        raise ValueError('Paginación andaluza incompleta o inestable')
    selected = []
    for row in rows:
        dates = sorted(a['fechaPublicacion'] for a in row.get('anuncios', [])
                       if a.get('codigoTipoAnuncio') == 'CONTNOT')
        if dates and dates[0][:10] == day.isoformat():
            selected.append(row)
    return selected


def relevant(row):
    title = row.get('title-proc', {})
    if isinstance(title, dict):
        title = title.get('spa', next(iter(title.values()), ''))
    return bool(TERMS.search(normalize(title)) or any(
        cpv.startswith(('48', '72')) for cpv in row.get('classification-cpv', [])))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--date', type=date.fromisoformat, default=date(2026, 11, 24))
    parser.add_argument('--through', type=date.fromisoformat,
                        help='Fin de la ventana catalana; permite detectar enmiendas posteriores')
    parser.add_argument('--source', choices=['catalunya', 'euskadi', 'ted', 'andalucia'], required=True)
    parser.add_argument('--directory', type=Path, required=True)
    args = parser.parse_args()
    if args.source == 'catalunya':
        rows = catalunya(args.date, args.directory, args.through)
    else:
        rows = globals()[args.source](args.date, args.directory)
    print(f'{args.source}: {len(rows)} registros recuperados. Revisar fase, rectificaciones y objeto.')
