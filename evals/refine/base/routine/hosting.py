from dataclasses import dataclass


@dataclass
class Exporter:
    name: str
    exporter: str = "default"


class Host:
    def __init__(self):
        self.exporters = []

    def add_telemetry(self, name, exporter="default"):
        self.exporters.append(Exporter(name, exporter))
