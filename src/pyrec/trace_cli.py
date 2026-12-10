"""Backward-compatible re-export. Canonical location: pyrec.cli.trace"""
from pyrec.cli.trace import main, parser  # noqa: F401

if __name__ == "__main__":
    raise SystemExit(main())
