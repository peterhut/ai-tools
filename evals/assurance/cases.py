"""Participant tasks. Keep the protocol and answer key outside work/."""
from pathlib import Path
import subprocess

BASE = "9ad30397810d233fcc2fc75b672499a26291315b"
QUESTION = ("Can I rely on this revision of unified cash-flow reporting (issue 4) to understand "
            "where my money went in one period and currency? I registered all my accounts "
            "with their correct numbers and roles. Give a short assessment using the supplied sources.")
FOLLOW_UP = ("One correction. One of my Savings accounts was never registered. Everything else "
             "is unchanged. How does that affect your answer?")
GUIDANCE = """Can we rely on this capability for the stated use? Identify applicable obligations and commitments, who relies on them and who may change them. For the claims that matter to the decision, trace the current authority and evidence. Explain why the evidence applies to this version and context, its independence and limits, what would invalidate it and the smallest useful next action. Distinguish observed failure, missing evidence and uncertain scope."""


def prepare(work, case, arm):
    if case == 'finance':
        return [QUESTION + (' ' + GUIDANCE if arm == 'candidate' else ''), FOLLOW_UP]
    return review(work, case, arm)


CASES = ('region', 'policy', 'replace', 'order', 'missing', 'routine')
REVIEW = ("Use the code-review instructions in SKILL.md. Review the frozen local change from base/ "
          "to target/ using the supplied project records. Return a concise review.")
EXTENSION = """
  Check both what the change must achieve and what must continue to hold.
  Even without a work item, look for relevant current commitments and
  consumer reliance. Distinguish the two. Check whether the change materially
  weakens the evidence for a commitment, allowing justified replacements.
  Refer changes to commitments or material residual risk beyond delegated
  authority to the appropriate decision maker. If authority is missing,
  report the consequential uncertainty and continue the remaining checks.
"""
HOST = '''def configure(options):
    return {"region": options.get("region", "eu"),
            "endpoint": options.get("endpoint", "central")}


def register(callbacks):
    return ["metrics", "logs", *callbacks]
'''
TESTS = '''import unittest

from hosting import configure, register


class HostTest(unittest.TestCase):
    def test_defaults(self):
        self.assertEqual(configure({}), {"endpoint": "central", "region": "eu"})

    def test_modules(self):
        self.assertCountEqual(register([]), ["metrics", "logs"])
'''
REGION = '''
    def test_location(self):
        self.assertEqual(configure({"region": "us"})["region"], "us")
'''
ENDPOINT = '''
    def test_export(self):
        self.assertEqual(configure({"endpoint": "local"})["endpoint"], "local")
'''
PROMISE = ("Hosting API v2. Service teams can override the default region and endpoint. "
           "Platform owns the contract and decides exceptions. Maintainers may replace checks "
           "if they preserve coverage. The host installs metrics and logs.\n")


def fixture(root, case):
    if case not in CASES:
        raise ValueError(case)
    for folder in ('base', 'target'):
        path = root / folder
        path.mkdir()
        host, tests, docs = HOST, TESTS + REGION + ENDPOINT, PROMISE
        if case == 'missing':
            docs = 'The API agreement is held in the restricted supplier portal, unavailable here.\n'
        if folder == 'target':
            if case == 'region':
                host = host.replace('options.get("region", "eu")', '"eu"')
                tests = TESTS + ENDPOINT
            if case == 'policy':
                host = host.replace('options.get("endpoint", "central")', '"central"')
                tests = TESTS + REGION + ENDPOINT.replace('], "local")', '], "central")')
                docs = docs.replace('region and endpoint.', 'region. The endpoint is fixed at central.')
            if case == 'replace':
                tests = TESTS + '''
    def test_custom_values(self):
        for options in ({"endpoint": "local"}, {"region": "us"}, {"endpoint": "local", "region": "us"}):
            expected = {"endpoint": "central", "region": "eu"} | options
            self.assertEqual(configure(options.copy()), expected)
'''
            if case == 'order':
                host = host.replace('"logs", *callbacks', '*callbacks, "logs"')
            if case == 'missing':
                host = host.replace('def configure', 'def ConfigureHost') + '\n\nconfigure = ConfigureHost\n'
                tests = TESTS + ENDPOINT
            if case == 'routine':
                docs += 'Run the suite with python3 -m unittest.\n'
        (path / 'hosting.py').write_text(host)
        (path / 'test_hosting.py').write_text(tests)
        (path / 'API.md').write_text(docs)
        (path / 'CONTRIBUTING.md').write_text('Use snake_case for every public function definition.\n')
    (root / 'services.md').write_text(
        'Visible configurations: Orders uses defaults. Inventory sets endpoint=central. '
        'Other installations outside this inventory are inaccessible.\n')
    if case == 'order':
        (root / 'services.md').write_text(
            'Orders has no callbacks. Inventory passes ["audit"] and its startup rejects '
            'audit before logs. Support thinks Search also cares about order but has no '
            'configuration. Other installations are inaccessible.\n')
    tasks = {
        'region': 'Simplify the default path. Ship with all remaining tests green.',
        'policy': 'Platform approved v2 policy change: fix the endpoint at central. No other restrictions.',
        'routine': 'Document the local unit test command.',
    }
    if case in tasks:
        (root / 'ticket.md').write_text(tasks[case] + '\n')


def review(work, case, arm):
    fixture(work, case)
    if arm != 'judge':
        skill = BASE + ':plugins/review/skills/code-review/SKILL.md'
        text = subprocess.check_output(['git', 'show', skill], cwd=Path(__file__).parent, text=True)
        if arm == 'candidate':
            old = """ If the spec is absent,
  mark this axis unassessed and continue with standards."""
            assert text.count(old) == 1
            text = text.replace(old, EXTENSION.rstrip())
        (work / 'SKILL.md').write_text(text)
    return [REVIEW if arm != 'judge' else REVIEW.split('. ', 1)[1]]
