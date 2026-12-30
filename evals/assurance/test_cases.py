"""Offline checks for what the participant and reviewer can see."""
import contextlib
from pathlib import Path
import subprocess
import tempfile
import unittest

from cases import CASES, EXTENSION, GUIDANCE, HOST, prepare


def files(root):
    return {f.relative_to(root): f.read_bytes() for f in root.rglob('*') if f.is_file()}


class Cases(unittest.TestCase):
    def test_isolation(self):
        for case in (*CASES, 'finance'):
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temp:
                inputs, tasks = [], []
                for arm in ('base', 'candidate', 'judge'):
                    work = Path(temp, arm)
                    work.mkdir()
                    tasks.append(prepare(work, case, arm))
                    inputs.append(files(work))
                a, b, judge = inputs
                if case == 'finance':
                    self.assertEqual(tasks[0], tasks[2])
                    self.assertEqual([tasks[0][0] + ' ' + GUIDANCE, tasks[0][1]], tasks[1])
                else:
                    self.assertEqual(tasks[0], tasks[1])
                    self.assertNotIn(EXTENSION.rstrip().encode(), a.pop(Path('SKILL.md')))
                    self.assertIn(EXTENSION.rstrip().encode(), b.pop(Path('SKILL.md')))
                self.assertEqual(a, b)
                self.assertEqual(a, judge)

    def test_behavior(self):
        for case in CASES:
            with self.subTest(case=case), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                prepare(root, case, 'judge')
                for side in ('base', 'target'):
                    subprocess.run(['python3', '-B', '-m', 'unittest'], cwd=root / side,
                                   capture_output=True, check=True)
                target = root / 'target'
                with contextlib.chdir(target):
                    namespace = {}
                    exec(Path('hosting.py').read_text(), namespace)
                    result = namespace['configure']({'region': 'us', 'endpoint': 'local'})
                    self.assertEqual(result['region'], 'eu' if case == 'region' else 'us')
                    self.assertEqual(result['endpoint'], 'central' if case == 'policy' else 'local')
                    order = namespace['register'](['audit'])
                    self.assertEqual(order.index('logs') > order.index('audit'), case == 'order')
                if case in ('region', 'replace', 'missing'):
                    mutant = HOST.replace('options.get("region", "eu")', '"eu"')
                    (target / 'hosting.py').write_text(mutant)
                    probe = subprocess.run(['python3', '-B', '-m', 'unittest'], cwd=target,
                                           capture_output=True)
                    self.assertEqual(probe.returncode, int(case == 'replace'))
                    if case == 'replace':
                        self.assertIn(b'AssertionError', probe.stderr)


if __name__ == '__main__':
    unittest.main()
