import sys
import unittest
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from candidates import parse_entry, scan


def entry(amount='69999.99', date='2026-11-24', notice='DOC_CN'):
    return ET.fromstring(f'''<entry xmlns="http://www.w3.org/2005/Atom" xmlns:c="urn:test">
    <id>test:1</id><title>Desarrollo web</title><updated>2026-11-24T12:00:00+01:00</updated>
    <c:ContractFolderStatus><c:ProcurementProject><c:Name>Desarrollo web</c:Name>
    <c:BudgetAmount>{f'<c:TaxExclusiveAmount>{amount}</c:TaxExclusiveAmount>' if amount else ''}</c:BudgetAmount>
    </c:ProcurementProject><c:ValidNoticeInfo><c:NoticeTypeCode>{notice}</c:NoticeTypeCode>
    <c:AdditionalPublicationStatus><c:AdditionalPublicationDocumentReference>
    <c:IssueDate>{date}</c:IssueDate></c:AdditionalPublicationDocumentReference>
    </c:AdditionalPublicationStatus></c:ValidNoticeInfo></c:ContractFolderStatus></entry>''')


class CandidateTests(unittest.TestCase):
    def test_coverage_audit_can_retain_unrecognized_titles(self):
        candidate = entry()
        candidate.find('{http://www.w3.org/2005/Atom}title').text = 'Proyecto Zeta'
        candidate.find('.//{urn:test}Name').text = 'Proyecto Zeta'
        self.assertIsNone(parse_entry(candidate, 'test', '2026-11-24'))
        self.assertEqual(parse_entry(candidate, 'test', '2026-11-24', filter_topic=False)['title'],
                         'Proyecto Zeta')

    def test_strict_limit(self):
        self.assertEqual(parse_entry(entry(), 'test', '2026-11-24')['amount_status'], 'under_limit')
        self.assertEqual(parse_entry(entry('70000'), 'test', '2026-11-24')['amount_status'], 'over_limit')

    def test_update_is_not_publication(self):
        self.assertIsNone(parse_entry(entry(date='2026-11-23'), 'test', '2026-11-24'))

    def test_award_remains_uncertain_not_initial_notice(self):
        candidate = parse_entry(entry(notice='DOC_CAN_ADJ'), 'test', '2026-11-24')
        self.assertIsNone(candidate['initial_notice_date'])
        self.assertEqual(candidate['decision'], 'pending')

    def test_missing_budget_not_zero(self):
        self.assertEqual(parse_entry(entry(amount=''), 'test', '2026-11-24')['amount_status'], 'missing')

    def test_duplicates_keep_earlier_notice(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'source.atom'
            root = ET.Element('{http://www.w3.org/2005/Atom}feed')
            root.extend([entry(), entry(date='2026-11-23')])
            ET.ElementTree(root).write(path, encoding='utf-8')
            records, count = scan([path], '2026-11-24')
            self.assertEqual(count, 2)
            self.assertEqual(records, [])

    def test_duplicates_are_not_multiple_tenders(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'source.atom'
            root = ET.Element('{http://www.w3.org/2005/Atom}feed')
            root.extend([entry(), entry()])
            ET.ElementTree(root).write(path, encoding='utf-8')
            records, _ = scan([path], '2026-11-24')
            self.assertEqual(len(records), 1)


if __name__ == '__main__':
    unittest.main()
