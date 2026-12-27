"""HTTP client shared by internal services."""
from .settings import attempts


class Unavailable(Exception):
    """The service timed out or the connection dropped."""


class Client:
    def __init__(self, service, transport, attempts=None, timeout=10):
        self.service = service
        self.transport = transport
        self.explicit = attempts
        self.timeout = timeout

    def send(self, method, path, body=None):
        remaining = attempts(self.service, self.explicit)
        while True:
            remaining -= 1
            try:
                return self.transport(method, path, body, self.timeout)
            except Unavailable:
                if remaining <= 0:
                    raise
