"""Exercise the local link checks with synthetic source and xUnit results."""
import hashlib
from pathlib import Path
import re
import tempfile
import xml.etree.ElementTree as ET

METHOD = 'CreditsReduceNetCharges'
OTHER_METHOD = 'PeriodBoundariesAreInclusive'
SOURCE = 'tests/Example.Tests/ChargeTests.cs'
TEST_TYPE = 'Example.Tests.ChargeTests'
CLAUSE = 'Credits reduce net charges in the selected period.'
LINK = f' [Check: {METHOD}]({SOURCE})'
PATTERN = re.compile(r'\[Check: (\w+)\]\(([^)]+)\)')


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
                   and t.get('type') == TEST_TYPE]
        if len(matches) != 1 or matches[0].get('result') != 'Pass':
            findings.add('no unique passing result')
    return findings


def exercise(root):
    # These declarations and results are fabricated to exercise the parser.
    source = root / SOURCE
    source.parent.mkdir(parents=True)
    source.write_text(
        'public class ChargeTests {\n'
        f'    public void {METHOD}() {{}}\n'
        f'    public void {OTHER_METHOD}() {{}}\n'
        '}\n'
    )
    report = ET.Element('assemblies')
    assembly = ET.SubElement(report, 'assembly')
    group = ET.SubElement(assembly, 'collection')
    for method in (METHOD, OTHER_METHOD):
        ET.SubElement(group, 'test', {
            'method': method, 'source-file': '/' + SOURCE, 'type': TEST_TYPE, 'result': 'Pass',
        })
    xml = ET.tostring(report)
    base = CLAUSE + LINK
    rev = 'candidate'

    def check(name, expected, doc=base, report=xml, build=rev, signed=None):
        receipt = (build, hashlib.sha256(report if signed is None else signed).hexdigest())
        actual = inspect(root, base, doc, rev, receipt, report)
        if actual != expected:
            raise AssertionError((name, actual, expected))
        print(name, sorted(actual))

    check('retained', set())
    check('deleted', {'removed'}, CLAUSE)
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
    check('different passing check needs review', {'removed'}, base.replace(METHOD, OTHER_METHOD))


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as temp:
        exercise(Path(temp))
