"""Registra integridad de archivos descargados y manifiestos de documentos."""
import hashlib
import json
import zipfile
from datetime import datetime, timezone
from pathlib import Path

sources = []
for path, url in [
    (Path('data/raw/perfiles_202611.zip'), 'https://contrataciondelsectorpublico.gob.es/sindicacion/sindicacion_643/licitacionesPerfilesContratanteCompleto3_202611.zip'),
    (Path('data/raw/agregadas_alt_202611.zip'), 'https://contrataciondelestado.es/sindicacion/sindicacion_1044/PlataformasAgregadasSinMenores_202611.zip'),
    (Path('data/raw/menores_202611.zip'), 'https://contrataciondelestado.es/sindicacion/sindicacion_1143/contratosMenoresPerfilesContratantes_202611.zip')]:
    with path.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    with zipfile.ZipFile(path) as archive:
        bad = archive.testzip()
        if bad:
            raise ValueError(f'CRC inválido: {bad}')
        atom_count = sum(n.endswith('.atom') for n in archive.namelist())
    sources.append({'file': str(path), 'url': url, 'sha256': digest, 'bytes': path.stat().st_size,
                    'atom_files': atom_count, 'crc': 'verified'})
documents = [json.loads(p.read_text(encoding='utf-8')) | {'file': str(p.with_suffix(''))}
             for p in Path('data/raw/documents').rglob('*.json')]
captures = []
for folder in ['data/raw/perfiles_feed', 'data/raw/agregadas_feed']:
    for metadata in sorted(Path(folder).glob('*.atom.json')):
        captures.append(json.loads(metadata.read_text(encoding='utf-8')) |
                        {'file': str(metadata.with_suffix(''))})

checks = Path('data/raw/checks')
urls = {
    'catalunya_day': 'https://analisi.transparenciacatalunya.cat/resource/ybgg-dgi6.json',
    'catalunya_included': 'https://analisi.transparenciacatalunya.cat/resource/ybgg-dgi6.json',
    'catalunya_window.json': 'https://analisi.transparenciacatalunya.cat/resource/ybgg-dgi6.json',
    'euskadi_90': 'https://opendata.euskadi.eus/contenidos/ds_contrataciones/ultimas_contrataciones_admin/opendata/contratos.json',
    'euskadi_day_api': 'https://api.euskadi.eus/procurements/contracting-notices?publication-date.gt=2026-11-23&publication-date.lt=2026-11-25&itemsOfPage=50&currentPage=1',
    'galicia_recent': 'https://www.contratosdegalicia.gal/ultimasPublicaciones.jsp?lang=es',
    'navarra_results': 'https://hacienda.navarra.es/sicpportal/mtoBuscadorAnuncios.aspx',
    'madrid_calls': 'https://contratos-publicos.comunidad.madrid/contratos/contratos?createddate=24-11-2026&createddate_1=24-11-2026&tipo_publicacion=4',
    'andalucia_amaya_detail.json': 'https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc-front-publico/elastic/sirec_pdc_expedientes_details/_search?pretty',
    'andalucia_rtva_exact.json': 'https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc-front-publico/elastic/sirec_pdc_expedientes/_search?pretty',
}
for page in range(2, 18):
    urls[f'euskadi_page_{page}.json'] = (
        'https://api.euskadi.eus/procurements/contracting-notices?publication-date.gt=2026-11-23'
        f'&publication-date.lt=2026-11-25&itemsOfPage=50&currentPage={page}')
for page in [1, 2]:
    urls[f'ted_review_{page}.json'] = 'https://api.ted.europa.eu/v3/notices/search'
for page in [0, 1]:
    urls[f'andalucia_window_{page}.json'] = (
        'https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/'
        'pdc-front-publico/elastic/sirec_pdc_expedientes/_search?pretty')
for name in ['cat_publication_22', 'cat_publication_38', 'cat_publication_175', 'cat_publication_210']:
    urls[name] = json.loads((checks / (name + '.meta.json')).read_text())['url']
for name, url in urls.items():
    path = checks / name
    with path.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    captures.append({'file': str(path), 'url': url, 'sha256': digest, 'bytes': path.stat().st_size})
for metadata in sorted((checks / 'cat_window').glob('*.meta.json')):
    path = metadata.with_name(metadata.name.removesuffix('.meta.json') + '.json')
    item = json.loads(metadata.read_text(encoding='utf-8'))
    captures.append(item | {'file': str(path), 'bytes': path.stat().st_size})

failures = []
regional_metadata = [*Path('data/raw/regional').rglob('*.meta.json'),
                     *Path('data/raw/regional_alt').rglob('*.meta.json')]
for metadata in sorted(regional_metadata):
    item = json.loads(metadata.read_text(encoding='utf-8'))
    if 'error' in item and 'file' not in item:
        failures.append(item | {'metadata_file': str(metadata)})
        continue
    stem = metadata.name.removesuffix('.meta.json')
    paths = ([Path(item['file'])] if 'file' in item else
             [metadata.with_name(stem + suffix) for suffix in ['', '.html', '.pdf', '.json']])
    path = next((p for p in paths if p.is_file()), None)
    if path is None:
        raise FileNotFoundError(f'Falta la captura de {metadata}')
    with path.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    if digest != item['sha256']:
        raise ValueError(f'Huella regional incorrecta: {path}')
    captures.append(item | {'file': str(path), 'bytes': path.stat().st_size})

annex = Path('Cuadro_Características_Comunicación.pdf')
with annex.open('rb') as stream:
    annex_hash = hashlib.file_digest(stream, 'sha256').hexdigest()
documents.append({'file': str(annex), 'origin': 'user_supplied_official_download',
                  'sha256': annex_hash, 'bytes': annex.stat().st_size})
output = {'audited_at': datetime.now(timezone.utc).isoformat(), 'sources': sources,
          'documents': documents, 'coverage_captures': captures, 'coverage_failures': failures}
Path('data/sources.json').write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding='utf-8')
print(f'{len(sources)} ZIP íntegros; {len(documents)} documentos; {len(captures)} capturas de contraste')
