"""Settings for the shared client."""
import json
import os

DEFAULT_ATTEMPTS = 1


def attempts(service, explicit=None, root="."):
    """The caller's argument wins, then the environment, then the service's file."""
    if explicit is not None:
        return explicit
    if "HTTPKIT_ATTEMPTS" in os.environ:
        return int(os.environ["HTTPKIT_ATTEMPTS"])
    try:
        with open(os.path.join(root, service, "httpkit.json")) as file:
            return json.load(file)["attempts"]
    except (FileNotFoundError, KeyError):
        return DEFAULT_ATTEMPTS
