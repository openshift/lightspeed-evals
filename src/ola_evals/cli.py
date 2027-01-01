"""Command-line entry point for ``ola-evals``.

Commands are added in follow-up changes; see ARCHITECTURE.md for the target set.
"""

import argparse
from collections.abc import Sequence

from ola_evals import __version__


def build_parser() -> argparse.ArgumentParser:
    """Return the top-level argument parser."""
    parser = argparse.ArgumentParser(
        prog="ola-evals",
        description="Evaluate and test a deployed OpenShift Lightspeed system.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return the process exit code."""
    parser = build_parser()
    parser.parse_args(argv)
    parser.print_help()
    return 0
