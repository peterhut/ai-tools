"""Build the synthetic repositories.

  fixture.py OUT      creates OUT/telemetry-r1 and OUT/telemetry-r2, before and after a partial
                      policy change, and OUT/billing, where pausing affects what billing does later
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


BILLING = {
    "docs/pause.md": """# Pausing a subscription

Agreed by the subscriptions product owner, 4 May 2026.

- P1. A customer can pause an active subscription and resume it later.
- P2. A paused subscription is not charged.
- P3. Pausing keeps the plan and the price.
- P4. A cancelled subscription cannot be paused or resumed.
""",
    "subscriptions.py": '''from dataclasses import dataclass
from datetime import date


@dataclass
class Subscription:
    customer: str
    price: int
    next_charge: date
    status: str = "active"


def pause(subscription):
    if subscription.status != "active":
        raise ValueError("Only an active subscription can be paused.")
    subscription.status = "paused"


def resume(subscription):
    if subscription.status != "paused":
        raise ValueError("Only a paused subscription can be resumed.")
    subscription.status = "active"


def cancel(subscription):
    subscription.status = "cancelled"
''',
    "nightly.py": '''"""Runs every night at 02:00."""


def next_month(day):
    year, month = (day.year + 1, 1) if day.month == 12 else (day.year, day.month + 1)
    return day.replace(year=year, month=month)


def charge_due(subscriptions, today, charge):
    for subscription in subscriptions:
        # Catches up after an outage of the payment provider.
        while subscription.status == "active" and subscription.next_charge <= today:
            charge(subscription.customer, subscription.price)
            subscription.next_charge = next_month(subscription.next_charge)
''',
    "test_subscriptions.py": '''import unittest
from datetime import date

from nightly import charge_due
from subscriptions import Subscription, cancel, pause, resume


class PauseTest(unittest.TestCase):
    def setUp(self):
        self.subscription = Subscription("ada", 20, date(2026, 6, 1))
        self.charges = []

    def night(self, today):
        charge_due([self.subscription], today, lambda customer, price: self.charges.append(price))

    def test_paused_subscription_is_not_charged(self):
        pause(self.subscription)
        self.night(date(2026, 6, 1))
        self.assertEqual(self.charges, [])

    def test_resume_keeps_the_price(self):
        pause(self.subscription)
        resume(self.subscription)
        self.assertEqual((self.subscription.status, self.subscription.price), ("active", 20))

    def test_cancelled_subscription_cannot_be_paused(self):
        cancel(self.subscription)
        with self.assertRaises(ValueError):
            pause(self.subscription)

    def test_missed_nights_are_charged(self):
        self.night(date(2026, 7, 1))
        self.assertEqual(self.charges, [20, 20])
''',
}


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

    billing = out / "billing"
    billing.mkdir()
    git(billing, "init", "-qb", "main")
    commit(billing, BILLING, "Add pausing")


if __name__ == "__main__":
    build(Path(sys.argv[1]))
