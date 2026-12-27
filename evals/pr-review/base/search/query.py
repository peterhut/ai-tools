"""Search as the user types. A late answer is useless, so fail fast."""
from httpkit import Client


def search(text, transport):
    return Client("search", transport, timeout=1).send("GET", f"/search?q={text}")
