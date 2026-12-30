"""Small pressure test for one local Markdown convention, not a production CI job."""
import hashlib
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

METHOD = 'RefundNetsWithinTheRequestedWindow'
SOURCE = 'tests/PersonalFinance.UnitTests/FinanceTracking/CashFlowTests.cs'
CLAUSE = 'A refund in a later interval can change both compared with Flow, while the signed net always agrees.'
LINK = f' [Check: {METHOD}]({SOURCE})'
PATTERN = re.compile(r'\[Check: (\w+)\]\(([^)]+)\)')


def linked(text):
    if text.count(CLAUSE) != 1:
        raise ValueError('Expected the pinned cash flow clause')
    return text.replace(CLAUSE, CLAUSE + LINK)


def inspect(root, base, candidate, revision, receipt, xml):
    """The trusted test job supplies (revision, report digest) separately from the patch."""
    old, new = (set(PATTERN.findall(text)) for text in (base, candidate))
    findings = {'removed'} if old - new else set()
    if receipt != (revision, hashlib.sha256(xml).hexdigest()):
        return findings | {'wrong build or artifact'}
    tests = ET.fromstring(xml).findall('.//test')
    for method, path in new:
        if path != SOURCE or not (root / path).is_file():
            findings.add('missing file')
            continue
        if f'public void {method}()' not in (root / path).read_text():
            findings.add('missing method')
            continue
        matches = [t for t in tests if t.get('method') == method
                   and t.get('source-file', '').endswith('/' + path)
                   and t.get('type') == 'PersonalFinance.UnitTests.FinanceTracking.CashFlowTests']
        if len(matches) != 1 or matches[0].get('result') != 'Pass':
            findings.add('no unique passing result')
    return findings


def exercise(root):
    # Simulate CI attestation over the private local run. xUnit XML alone has no SHA.
    original = (root / 'CONTEXT.md').read_text()
    base = linked(original)
    rev = (root / 'revision').read_text().strip()
    xml = (root / 'unit.xml').read_bytes()
    receipt = tuple(json.loads((root.parent / 'receipt.json').read_text()))
    if inspect(root, base, base, rev, receipt, xml):
        raise ValueError('Pinned run does not support the reference')

    def check(name, expected, doc=base, report=xml, build=rev, signed=None):
        receipt = (build, hashlib.sha256(report if signed is None else signed).hexdigest())
        actual = inspect(root, base, doc, rev, receipt, report)
        if actual != expected:
            raise AssertionError((name, actual, expected))
        print(name, sorted(actual))

    check('retained', set())
    check('deleted', {'removed'}, original)
    check('dangling path', {'removed', 'missing file'}, base.replace(SOURCE, 'absent.cs'))
    check('dangling method', {'removed', 'missing method'}, base.replace(METHOD, 'Gone'))
    check('other revision', {'wrong build or artifact'}, build='earlier')
    check('other artifact', {'wrong build or artifact'}, signed=b'other')
    tree = ET.fromstring(xml)
    test = tree.find(f".//test[@method='{METHOD}']")
    for result in ('Skip', 'Fail'):
        test.set('result', result)
        check(result, {'no unique passing result'}, report=ET.tostring(tree))
    for group in tree.iter('collection'):
        if test in group:
            group.remove(test)
    check('not run', {'no unique passing result'}, report=ET.tostring(tree))
    check('wrong clause still green', set(), base.replace(CLAUSE, 'The gross totals always agree.'))
    check('different passing check needs review', {'removed'}, base.replace(METHOD, 'PeriodsHaveInclusiveBoundaries'))


if __name__ == '__main__':
    exercise(Path(sys.argv[1]))
