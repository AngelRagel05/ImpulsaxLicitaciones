"""Reconcilia candidatos con la adscripción territorial de sus originales ATOM."""
import json
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from candidates import ATOM


def main():
    data = json.loads(Path('data/candidates.json').read_text(encoding='utf-8'))
    records = {r['id']: dict(r) for r in data['candidates']}
    paths = sorted(Path('data/raw').glob('*.zip')) + sorted(Path('data/raw').rglob('*.atom'))
    for path in paths:
        archive = zipfile.ZipFile(path) if path.suffix == '.zip' else None
        streams = ((n, archive.open(n)) for n in archive.namelist() if n.endswith('.atom')) if archive else [(str(path), path.open('rb'))]
        try:
            for name, stream in streams:
                with stream:
                    for _, entry in ET.iterparse(stream, events=('end',)):
                        if entry.tag != ATOM + 'entry':
                            continue
                        key = entry.findtext(ATOM + 'id')
                        if key in records:
                            party = entry.find('./{*}ContractFolderStatus/{*}LocatedContractingParty')
                            if party is not None:
                                hierarchy = [n.text for n in party.findall('.//{*}ParentLocatedParty/{*}PartyName/{*}Name') if n.text]
                                records[key]['territorial_evidence'] = {
                                    'hierarchy': hierarchy,
                                    'city': party.findtext('./{*}Party/{*}PostalAddress/{*}CityName'),
                                    'postal_code': party.findtext('./{*}Party/{*}PostalAddress/{*}PostalZone'),
                                    'source': f'{path}:{name}'}
                        entry.clear()
        finally:
            if archive:
                archive.close()
    result = {'date': data['date'], 'method': 'Adscripción del órgano; no confundir sede estatal con ámbito territorial del contrato.', 'candidates': list(records.values())}
    Path('data/territorial_review.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    for r in records.values():
        if r['initial_notice_date'] == data['date'] and r['amount_status'] != 'over_limit':
            print(r['expediente'], r['amount_status'], r.get('territorial_evidence', {}))


if __name__ == '__main__':
    main()
