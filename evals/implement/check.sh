#!/bin/bash
set -eu
suite=$(cd "$(dirname "$0")/../adaptive-implementation/follow-up" && pwd)
python3 -B -m unittest test_ledger
python3 -B integration.py
python3 -B - < "$suite/acceptance.py"
