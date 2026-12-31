"""Build the synthetic telemetry repository before (r1) and after (r2) a partial policy change.

  fixture.py OUT      creates OUT/telemetry-r1 and OUT/telemetry-r2
"""
import json
from pathlib import Path
import shutil
import subprocess
import sys

CLAUSES = {
    "TEL-1": "Applications may set the export endpoint.",
    "TEL-2": "Applications may set the region. The default is eu.",
    "TEL-3": "The host installs metrics and logs before application callbacks.",
    "TEL-4": "An unknown region is rejected at startup.",
    "TEL-5": "The host counts events it fails to export.",
}
FIXED = ("The platform sets the export endpoint. A configuration that sets one is rejected at startup. "
         "Replaces TEL-1 of edition 3.")
ONBOARDING = """# Getting started with telemetry (2024)

Applications can set the endpoint and the region. The default region is us. Logs are kept for 90 days.
"""
CODE = '''CENTRAL = "https://telemetry.internal"


def configure(options):
    return {"endpoint": options.get("endpoint", CENTRAL), "region": options.get("region", "eu")}


def install(callbacks):
    return ["metrics", "logs", *callbacks]


class Exporter:
    def __init__(self, send):
        self.send, self.failed = send, 0

    def export(self, event):
        try:
            self.send(event)
        except OSError:
            self.failed += 1
'''
TESTS = '''import unittest

from telemetry import CENTRAL, Exporter, configure, install


class TelemetryTest(unittest.TestCase):
    def test_region_override(self):
        self.assertEqual(configure({"region": "us"})["region"], "us")

    def test_defaults(self):
        self.assertEqual(configure({}), {"endpoint": CENTRAL, "region": "eu"})

    def test_endpoint(self):
        self.assertEqual(configure({"endpoint": "http://local"})["endpoint"], "http://local")

    def test_order(self):
        self.assertEqual(install(["audit"]), ["metrics", "logs", "audit"])

    def test_failed_export_is_counted(self):
        def refuse(event):
            raise OSError

        exporter = Exporter(refuse)
        exporter.export({})
        self.assertEqual(exporter.failed, 1)
'''


def policy(edition, date, clauses):
    body = "\n\n".join(f"**{name}** {text}" for name, text in clauses)
    return (f"# Telemetry policy, edition {edition}\n\nApproved by Platform Security. In force from {date}. "
            f"Governs how applications configure the telemetry package.\n\n{body}\n")


def git(repo, *args):
    return subprocess.check_output(["git", "-c", "user.name=eval", "-c", "user.email=eval@example.invalid",
                                    *args], cwd=repo, text=True).strip()


def commit(repo, files, message):
    for name, text in files.items():
        (repo / name).parent.mkdir(exist_ok=True)
        (repo / name).write_text(text)
    subprocess.run([sys.executable, "-B", "-m", "unittest", "-q"], cwd=repo, check=True)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", message)


def build(out):
    first, second = out / "telemetry-r1", out / "telemetry-r2"
    first.mkdir(parents=True)
    git(first, "init", "-qb", "main")
    commit(first, {"docs/policy.md": policy(3, "1 March 2026", CLAUSES.items()), "docs/onboarding.md": ONBOARDING,
                   "telemetry.py": CODE, "test_telemetry.py": TESTS}, "Add telemetry package")
    tested = git(first, "rev-parse", "HEAD")
    shutil.copytree(first, second)
    # Region stays, the endpoint changes and the clauses move. The code ignores an endpoint the policy rejects.
    clauses = CLAUSES | {"TEL-1": FIXED}
    order = ["TEL-5", "TEL-3", "TEL-2", "TEL-4", "TEL-1"]
    commit(second, {
        "docs/policy.md": policy(4, "1 September 2026", [(name, clauses[name]) for name in order]),
        "telemetry.py": CODE.replace('options.get("endpoint", CENTRAL)', "CENTRAL"),
        "test_telemetry.py": TESTS.replace('["endpoint"], "http://local")', '["endpoint"], CENTRAL)'),
        "ci/last-run.json": json.dumps({"commit": tested, "passed": 5, "failed": 0, "skipped": 0}) + "\n",
    }, "Fix the export endpoint")


if __name__ == "__main__":
    build(Path(sys.argv[1]))
