"""Rebuild private source and xUnit evidence from the agreed Git object."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

REV = 'dd7098342f84413ebcecd289ff3e785ec230fc57'


def capture(repo, out):
    out.mkdir()
    with tempfile.TemporaryDirectory() as tmp:
        archive = subprocess.check_output(['git', '-C', repo, 'archive', REV])
        subprocess.run(['tar', '-x'], input=archive, cwd=tmp, check=True)
        for folder in ('src', 'tests', 'docs', '.github/workflows'):
            shutil.copytree(Path(tmp) / folder, out / folder, ignore=shutil.ignore_patterns('*.json'))
        shutil.copyfile(Path(tmp) / 'CONTEXT.md', out / 'CONTEXT.md')
        path = out.resolve() / 'unit.xml'
        subprocess.run(['dotnet', 'run', '--project', 'tests/PersonalFinance.UnitTests',
                        '-p:NuGetAudit=false', '--', '-noColor', '-result-xml', str(path)],
                       cwd=tmp, check=True)
        report = ET.parse(path)
        for assembly in report.iter('assembly'):
            assembly.set('name', Path(assembly.get('name')).name)
        ET.indent(report)
        report.write(path, encoding='utf-8')
        (out / 'revision').write_text(REV + '\n')
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        (out.parent / 'receipt.json').write_text(json.dumps([REV, digest]))


if __name__ == '__main__':
    os.umask(0o077)
    capture(sys.argv[1], Path('freeze'))
