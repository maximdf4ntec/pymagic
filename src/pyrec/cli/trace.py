"""Second console entry: pyrec-trace."""
import argparse
import sys
from pyrec.cli import application_exit
from pyrec.models.errors import PyrecError
from pyrec.cli.runner import run_script


def parser():
    result = argparse.ArgumentParser(prog="pyrec-trace")
    result.add_argument("--output", "-o", required=True)
    result.add_argument("--project-root", action="append", dest="roots")
    result.add_argument("--capture-files", action="store_true")
    result.add_argument("script")
    result.add_argument("arguments", nargs=argparse.REMAINDER)
    return result


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        artifact = run_script(args.script, args.arguments, mode="trace", output=args.output,
                              project_roots=args.roots, capture_files=args.capture_files)
    except PyrecError as exc:
        print("pyrec-trace: " + str(exc), file=sys.stderr)
        return 2
    except SystemExit as exc:
        return application_exit(exc)
    except Exception as exc:
        print("application failed: " + type(exc).__name__ + ": " + str(exc), file=sys.stderr)
        return 1
    print("pyrec-trace: " + str(len(artifact["events"])) + " invocations -> " + args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
