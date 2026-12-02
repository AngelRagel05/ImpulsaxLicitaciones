"""Genera candidatos auditables: nunca decide inclusión temática definitiva."""
import argparse
import json
import re
import unicodedata
import zipfile
import xml.etree.ElementTree as ET
from decimal import Decimal
from pathlib import Path

ATOM = '{http://www.w3.org/2005/Atom}'
TERMS = re.compile(r'web|software|programari|informat|intelig|intel.lig|aplicaci|aplicatiu|portal|digital|automat|plataform|desarroll|desenvol|integraci|datos|dades|chatbot|machine learning|aprendizaje')


def normalize(value):
    return ''.join(c for c in unicodedata.normalize('NFKD', value.lower()) if not unicodedata.combining(c))


def text(node, path):
    return node.findtext(path, default='') if node is not None else ''


def parse_entry(entry, source, target, filter_date=True, filter_topic=True):
    status = entry.find('./{*}ContractFolderStatus')
    if status is None:
        return None
    project = status.find('./{*}ProcurementProject')
    title = text(project, './{*}Name') or text(entry, ATOM + 'title')
    cpvs = sorted({n.text for n in status.findall('.//{*}ItemClassificationCode') if n.text})
    if filter_topic and not (TERMS.search(normalize(title)) or any(c.startswith(('48', '72')) for c in cpvs)):
        return None
    notices = []
    for notice in status.findall('./{*}ValidNoticeInfo'):
        kind = text(notice, './{*}NoticeTypeCode')
        for publication in notice.findall('./{*}AdditionalPublicationStatus'):
            notices.append({'type': kind, 'media': text(publication, './{*}PublicationMediaName'),
                            'date': text(publication, './/{*}IssueDate')})
    initial = sorted(n['date'] for n in notices if n['type'] == 'DOC_CN' and n['date'])
    amount = text(project, './{*}BudgetAmount/{*}TaxExclusiveAmount')
    dated = bool(initial and initial[0] == target)
    # Sin anuncios estructurados: conservar posibles candidatos para verificación.
    uncertain = not initial and text(entry, ATOM + 'updated')[:10] == target
    if filter_date and not (dated or uncertain):
        return None
    docs = []
    for reference in status:
        if reference.tag.endswith('DocumentReference'):
            docs.append({'type': reference.tag.split('}')[-1], 'name': text(reference, './{*}ID'),
                         'url': text(reference, './/{*}URI')})
    lots = []
    for lot in status.findall('./{*}ProcurementProjectLot'):
        lot_project = lot.find('./{*}ProcurementProject')
        lots.append({'id': text(lot, './{*}ID'), 'title': text(lot_project, './{*}Name'),
                     'budget_ex_vat': text(lot_project, './{*}BudgetAmount/{*}TaxExclusiveAmount') or None,
                     'cpv': [n.text for n in lot.findall('.//{*}ItemClassificationCode') if n.text]})
    link = entry.find(ATOM + 'link')
    return {'id': text(entry, ATOM + 'id'), 'expediente': text(status, './{*}ContractFolderID'),
            'title': title, 'buyer': text(status, './{*}LocatedContractingParty/{*}Party/{*}PartyName/{*}Name'),
            'url': link.get('href', '') if link is not None else '', 'cpv': cpvs,
            'buyer_hierarchy': [n.text for n in status.findall('./{*}LocatedContractingParty//{*}ParentLocatedParty/{*}PartyName/{*}Name') if n.text],
            'budget_ex_vat': amount or None,
            'budget_total': text(project, './{*}BudgetAmount/{*}TotalAmount') or None,
            'estimated_value': text(project, './{*}BudgetAmount/{*}EstimatedOverallContractAmount') or None,
            'initial_notice_date': initial[0] if initial else None,
            'updated': text(entry, ATOM + 'updated'), 'notices': notices,
            'deadline_date': text(status, './{*}TenderingProcess/{*}TenderSubmissionDeadlinePeriod/{*}EndDate'),
            'deadline_time': text(status, './{*}TenderingProcess/{*}TenderSubmissionDeadlinePeriod/{*}EndTime'),
            'amount_status': 'missing' if not amount else 'under_limit' if Decimal(amount) < Decimal('70000') else 'over_limit',
            'decision': 'pending', 'documents': docs, 'lots': lots, 'source_files': [source]}


def scan(paths, target, filter_topic=True):
    records = {}
    count = 0
    for path in paths:
        if path.suffix == '.zip':
            archive = zipfile.ZipFile(path)
            files = ((n, archive.open(n)) for n in archive.namelist() if n.endswith('.atom'))
        else:
            files = [(str(path), path.open('rb'))]
        for name, stream in files:
            with stream:
                for _, entry in ET.iterparse(stream, events=('end',)):
                    if entry.tag != ATOM + 'entry':
                        continue
                    count += 1
                    record = parse_entry(entry, f'{path.name}:{name}', target,
                                         filter_date=False, filter_topic=filter_topic)
                    if record:
                        key = record['id']
                        previous = records.get(key)
                        if previous:
                            sources = sorted(set(previous['source_files'] + record['source_files']))
                            notices = {tuple(sorted(n.items())) for n in previous['notices'] + record['notices']}
                            record = max((record, previous), key=lambda r: r['updated'])
                            record['source_files'] = sources
                            record['notices'] = [dict(n) for n in sorted(notices)]
                            dates = sorted(n['date'] for n in record['notices'] if n['type'] == 'DOC_CN' and n['date'])
                            record['initial_notice_date'] = dates[0] if dates else None
                        records[key] = record
                    entry.clear()
        if path.suffix == '.zip':
            archive.close()
    candidates = [r for r in records.values() if r['initial_notice_date'] == target or
                  (r['initial_notice_date'] is None and r['updated'][:10] == target)]
    return sorted(candidates, key=lambda r: (r['amount_status'], r['buyer'], r['expediente'])), count


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sources', nargs='+', type=Path)
    parser.add_argument('--date', default='2026-11-24')
    parser.add_argument('--all-topics', action='store_true',
                        help='Auditoría de cobertura sin filtro por palabras clave o CPV')
    parser.add_argument('--output', type=Path, default=Path('data/candidates.json'))
    args = parser.parse_args()
    records, count = scan(args.sources, args.date, filter_topic=not args.all_topics)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({'date': args.date, 'entries_scanned': count, 'candidates': records}, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'{count} entradas; {len(records)} candidatos. Salida: {args.output}')
