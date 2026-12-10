"""First console entry: pyrec record / pyrec replay."""
import argparse
import sys
from pyrec.models.errors import PyrecError
from pyrec.cli.runner import run_script, replay_script


def parser():
    result = argparse.ArgumentParser(prog="pyrec")
    subs = result.add_subparsers(dest="command", required=True)
    record = subs.add_parser("record", help="record explicit project boundaries")
    record.add_argument("--output", "-o", required=True)
    record.add_argument("--project-root", action="append", dest="roots")
    record.add_argument("--capture-files", action="store_true")
    record.add_argument("script")
    record.add_argument("arguments", nargs=argparse.REMAINDER)
    replay = subs.add_parser("replay", help="replay a recorded Python script")
    replay.add_argument("baseline")
    replay.add_argument("--output", "-o", required=True)
    replay.add_argument("--allow-unused", action="store_true")
    return result


def application_exit(exc):
    if exc.code is None:
        return 0
    if type(exc.code) is int:
        return exc.code
    print(str(exc.code), file=sys.stderr)
    return 1


def main(argv=None):
    args = parser().parse_args(argv)
    try:
        if args.command == "record":
            artifact = run_script(args.script, args.arguments, output=args.output,
                                  project_roots=args.roots, capture_files=args.capture_files)
        else:
            artifact = replay_script(args.baseline, output=args.output, strict=not args.allow_unused)
    except PyrecError as exc:
        print("pyrec: " + str(exc), file=sys.stderr)
        return 2
    except SystemExit as exc:
        return application_exit(exc)
    except Exception as exc:
        print("application failed: " + type(exc).__name__ + ": " + str(exc), file=sys.stderr)
        return 1
    print("pyrec: " + artifact["mode"] + " -> " + args.output)
    print("invocations=" + str(len(artifact["events"])) +
          " ordinary_keys=" + str(len(artifact["calls"])) +
          " resources=" + str(len(artifact["resources"])))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
