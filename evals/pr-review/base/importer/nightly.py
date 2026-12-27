"""Import supplier files. The scheduler kills a file's import after 60 seconds."""
from httpkit import Client, Unavailable

TRIES = 4


def fetch(name, transport):
    client = Client("importer", transport)
    for attempt in range(TRIES):
        try:
            return client.send("GET", f"/files/{name}")
        except Unavailable:
            if attempt == TRIES - 1:
                raise
