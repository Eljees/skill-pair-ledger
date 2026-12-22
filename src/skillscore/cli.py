"""Explicit file inputs and packaged synthetic demos; no runner or network I/O."""
import argparse
from importlib import resources
from pathlib import Path
import sys
from typing import Sequence

from . import __version__
from .model import load_manifest, parse_manifest
from .paired import pair
from .report import render

FORMATS = ("text", "json", "html")
DEMOS = ("improves", "mixed")
PROGRAM = "skill-pair-ledger"


class _UsageError(Exception):
    """Arguments may contain private paths; never echo parser errors."""


class _PrivateParser(argparse.ArgumentParser):
    def error(self, message: str) -> None:
        raise _UsageError from None


def _integer_between(lower: int, upper: int):
    def validate(raw: str) -> int:
        if not raw.isascii() or not raw.isdecimal() or len(raw) > len(str(upper)):
            raise argparse.ArgumentTypeError("expected a bounded non-negative integer")
        value = int(raw)
        if not lower <= value <= upper:
            raise argparse.ArgumentTypeError("integer exceeds allowed range")
        return value
    return validate


def _coverage_flags(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--min-coverage", type=_integer_between(1, 100), metavar="PERCENT",
                        help="fail when comparable pairs cover less than 1–100% of the case count")
    parser.add_argument("--expected-cases", type=_integer_between(1, 8192), metavar="COUNT",
                        help="use this planned count instead of the observed union for the coverage gate")


def _options() -> argparse.ArgumentParser:
    parser = _PrivateParser(
        prog=PROGRAM,
        allow_abbrev=False,
        description="Compare paired supplied outcomes offline. No agent runs or scoring API.",
    )
    parser.add_argument("--version", action="version", version=f"{PROGRAM} {__version__}")
    commands = parser.add_subparsers(dest="action", required=True, parser_class=_PrivateParser)
    compare = commands.add_parser(
        "compare", allow_abbrev=False, help="compare two explicit local JSON manifests"
    )
    compare.add_argument("baseline", type=Path)
    compare.add_argument("candidate", type=Path)
    compare.add_argument("--format", choices=FORMATS, default="text")
    _coverage_flags(compare)
    demo = commands.add_parser(
        "demo", allow_abbrev=False, help="use only bundled synthetic manifests"
    )
    demo.add_argument("--fixture", choices=DEMOS, default="improves")
    demo.add_argument("--format", choices=FORMATS, default="text")
    _coverage_flags(demo)
    return parser


def _demo(name: str):
    base = resources.files("skillscore").joinpath("fixtures", name)
    return tuple(parse_manifest(base.joinpath(f"{variant}.json").read_bytes())
                 for variant in ("baseline", "candidate"))


def main(argv: Sequence[str] | None = None) -> int:
    """Exit 0 for a report, 1 for coverage policy failure, 2 for invalid input."""
    try:
        args = _options().parse_args(argv)
        if args.expected_cases is not None and args.min_coverage is None:
            raise _UsageError
    except _UsageError:
        sys.stderr.write(f"{PROGRAM}: invalid arguments. Use --help.\n")
        return 2

    try:
        if args.action == "demo":
            baseline, candidate = _demo(args.fixture)
        else:
            baseline, candidate = load_manifest(args.baseline), load_manifest(args.candidate)
    except (OSError, ValueError):
        sys.stderr.write(f"{PROGRAM}: could not read valid local manifests.\n")
        return 2

    try:
        result = pair(baseline, candidate)
    except ValueError:
        sys.stderr.write(f"{PROGRAM}: manifests have incompatible pairing metadata.\n")
        return 2

    coverage = result["coverage"]
    if args.expected_cases is not None and args.expected_cases < coverage["union"]:
        sys.stderr.write(f"{PROGRAM}: expected case count is smaller than the observed union.\n")
        return 2
    denominator = args.expected_cases if args.expected_cases is not None else coverage["union"]
    comparable = coverage["comparable"]
    output = render(result, args.format)
    sys.stdout.write(output if output.endswith("\n") else output + "\n")
    if args.min_coverage is not None and (
        denominator == 0 or 100 * comparable < args.min_coverage * denominator
    ):
        basis = "expected" if args.expected_cases is not None else "observed"
        sys.stderr.write(f"{PROGRAM}: coverage gate failed: {comparable}/{denominator} {basis} "
                         f"cases compared; requires {args.min_coverage}%.\n")
        return 1
    return 0
