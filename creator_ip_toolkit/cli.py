"""Command-line interface for Creator IP Toolkit."""

from __future__ import annotations

import argparse
import sys

from .clearance import clearance_checklist
from .splits import make_split_sheet, parse_contributor
from .takedown import takedown_notice


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="creator-ip-toolkit")
    sub = parser.add_subparsers(dest="command", required=True)

    split = sub.add_parser("split-sheet", help="Generate a Markdown split sheet")
    split.add_argument("--title", required=True)
    split.add_argument(
        "--contributor",
        action="append",
        required=True,
        help="'Name:percent' or 'Name:percent:role'; repeat per contributor",
    )

    clearance = sub.add_parser(
        "clearance", help="Generate a sample-clearance checklist"
    )
    clearance.add_argument("--uses-master", action="store_true")
    clearance.add_argument("--interpolates-composition", action="store_true")
    clearance.add_argument("--recognisable", action="store_true")
    clearance.add_argument("--commercial", action="store_true")

    takedown = sub.add_parser("takedown", help="Draft a takedown notice")
    takedown.add_argument("--owner", required=True)
    takedown.add_argument("--work", required=True)
    takedown.add_argument("--url", required=True)
    takedown.add_argument("--contact", default="")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "split-sheet":
            contributors = [parse_contributor(c) for c in args.contributor]
            print(make_split_sheet(args.title, contributors))
        elif args.command == "clearance":
            items = clearance_checklist(
                uses_master=args.uses_master,
                interpolates_composition=args.interpolates_composition,
                recognisable=args.recognisable,
                commercial=args.commercial,
            )
            print("# Sample Clearance Checklist\n")
            for item in items:
                print(f"- [ ] {item}")
            print("\n_Educational only — not legal advice._")
        elif args.command == "takedown":
            print(
                takedown_notice(
                    owner=args.owner,
                    work=args.work,
                    url=args.url,
                    contact=args.contact,
                )
            )
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
