"""Module execution entrypoint for ``python -m phi_works.orders``."""

from __future__ import annotations

import sys

from .app import run

__all__ = ["main"]


def main() -> None:
    """Invoke the ``phi-works-orders`` command-line interface."""
    raise SystemExit(run(sys.argv[1:]))


if __name__ == "__main__":
    main()
