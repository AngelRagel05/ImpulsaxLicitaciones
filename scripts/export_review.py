"""Exporta candidatos y decisiones sin convertir pendientes en resultados válidos."""
import csv
import json
from pathlib import Path

data = json.loads(Path('data/candidates.json').read_text(encoding='utf-8'))
review = json.loads(Path('data/review.json').read_text(encoding='utf-8'))
decisions = {r['expediente']: r for r in review['decisions']}
for group in review.get('title_review_exclusions', []):
    for identifier in group['expedientes']:
        decisions.setdefault(identifier, {'decision': 'excluded_topic_object_review', 'reason': group['reason']})
rows = []
for candidate in data['candidates']:
    decision = decisions.get(candidate['expediente'])
    if decision:
        status, reason = decision['decision'], decision['reason']
    elif candidate['amount_status'] == 'over_limit':
        status, reason = 'excluded_budget', 'Presupuesto sin IVA >= 70.000 €; revisar lotes aparte.'
    elif candidate['initial_notice_date'] is None:
        notice_types = {n['type'] for n in candidate['notices']}
        if notice_types and notice_types <= {'DOC_CAN_ADJ', 'DOC_FORM'}:
            status = 'excluded_publication_type'
            reason = ('El historial consultado aporta adjudicación/formalización, sin convocatoria inicial '
                      'DOC_CN del 24/11; no se incluye por la fecha de actualización. '
                      'Esta clasificación describe el registro disponible, no certifica un historial completo.')
        else:
            status, reason = 'pending_date', 'No consta anuncio inicial DOC_CN en el historial consultado; no incluir por actualización.'
    else:
        status, reason = 'pending_topic', 'Pendiente cerrar revisión temática; el filtro amplio no decide inclusión.'
    rows.append({'expediente': candidate['expediente'], 'organo': candidate['buyer'],
                 'titulo': candidate['title'], 'presupuesto_sin_iva': candidate['budget_ex_vat'],
                 'anuncio_inicial': candidate['initial_notice_date'], 'estado_revision': status,
                 'motivo': reason, 'enlace': candidate['url']})
with Path('data/review.csv').open('w', encoding='utf-8-sig', newline='') as output:
    writer = csv.DictWriter(output, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
print(f'{len(rows)} candidatos exportados; estados pendientes conservados')
