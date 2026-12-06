import argparse
import json
import sys

from benchforge.repository import inspect_repository
from benchforge.verification import verify_baseline


def main():
    parser = argparse.ArgumentParser(
        description="BenchForge AI - Coding Benchmark Task Factory"
    )

    commands = parser.add_subparsers(dest="command")

    inspect_parser = commands.add_parser(
        "inspect",
        help="Inspect a Git repository",
    )
    inspect_parser.add_argument(
        "--repo",
        default="workspace/click",
    )

    verify_parser = commands.add_parser(
        "verify",
        help="Verify repository commit and baseline tests",
    )
    verify_parser.add_argument(
        "--config",
        default="benchforge.toml",
    )

    args = parser.parse_args()

    try:
        if args.command == "inspect":
            result = inspect_repository(args.repo)
        elif args.command == "verify":
            result = verify_baseline(args.config)
        else:
            parser.print_help()
            return 0

        print(json.dumps(result, indent=4))

        if args.command == "verify":
            return 0 if result["verified"] else 1

        return 0

    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
