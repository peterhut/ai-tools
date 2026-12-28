import unittest

from hosting import Host


class RegistrationTest(unittest.TestCase):
    def test_registers_once(self):
        host = Host()
        host.add_telemetry(name="orders")
        host.add_telemetry(name="library")
        self.assertEqual([e.name for e in host.exporters], ["orders"])

    def test_explicit_exporter_wins(self):
        host = Host()
        host.add_telemetry(name="payments", exporter="redacting")
        self.assertEqual(host.exporters[0].exporter, "redacting")
