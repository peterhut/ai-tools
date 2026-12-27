import argparse
import json
import sys

from stockroom import counts
from stockroom.exports import csv_file

EXPORTS = {"csv": csv_file}


def main(argv=None):
    parser = argparse.ArgumentParser(prog="stockroom")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("sync-stock", help="send counts to head office").add_argument("file")
    commands.add_parser("low-stock", help="list items to reorder").add_argument("file")
    export = commands.add_parser("export", help="write counts to a file for a supplier")
    export.add_argument("file")
    export.add_argument("--format", choices=EXPORTS, default="csv")
    args = parser.parse_args(argv)
    data = counts.load(args.file)
    if args.command == "sync-stock":
        print(json.dumps(counts.message(data)))
    elif args.command == "low-stock":
        print("\n".join(counts.low(data)))
    else:
        EXPORTS[args.format].write(data, sys.stdout)


if __name__ == "__main__":
    main()
