# Verification report — pyrec-foundation 0.1.0

## Delivered implementation

Runnable record/replay and trajectory commands, explicit project boundaries,
typed JSON, ordinary matching, resource counters, file replay, async node
parentage, and ordinary development regression tests. No test-generation
product feature or advanced discovery/learning/validator system is included.

## Actual execution environment

- Python 3.14.2 on Emscripten (browser sandbox).
- No external services, network credentials, or database required.
- OS process spawning and native pip installation are unavailable here.
- The earlier temporary workspace reset before export. These results are from
  the restored final source included in this archive, not the lost workspace.

## Final results

| Check | Result |
|---|---:|
| Tests discovered | 364 |
| Synchronous tests passed | 346 |
| Async tests passed | 16 |
| Total passed | 362 |
| Skipped subprocess tests | 2 |
| Failures / errors | 0 / 0 |
| Python files syntax-compiled | 34 |
| Final CLI entry-function smoke checks | 5 passed |

Synchronous tests used unittest.TextTestRunner. The sandbox already owns an
event loop, so the exact async test methods were awaited directly with setup,
teardown, and cleanup. Native unittest runs these as IsolatedAsyncioTestCase.
Native per-test event-loop isolation was not exercised by this sandbox.

Skipped tests: ProcessCliTests.test_fresh_process_record_and_replay and
ProcessCliTests.test_fresh_process_async_trajectory. Both require OS processes.
They remain included and run on native Python. Console entry functions and
entry-point metadata were checked; installed shell wrappers were not run here.

## Covered behavior

- Typed-value matrices, exceptions, malformed artifacts and declarations.
- Ordinary identity/default binding, count checks, misses, duplicate outcomes.
- Raw snapshots before mutation, independent return-value reconstruction.
- Cursor execute/fetch/end-of-data/close with changing repeated-call outcomes.
- Protocol operation/argument mismatch, exceptions consuming counters,
  exhaustion checks, and different independent-resource interleavings.
- Async sibling parentage, cancellation, outliving parents, overlap rejection.
- File text/binary reads after deletion and replay writes without side effects.
- Direct project alias ownership and no vendor/builtin/class mutation.
- Root outcomes, context cleanup, failed session entry, argv/path restoration.
- Replay faults cannot be hidden by catching them and then exiting zero.
- Recording/replay and trajectory CLI functions plus cursor examples.

The suite is a regression baseline, not a claim of complete branch coverage.
Native CPython 3.11–3.14 and Windows/Linux are configured in CI but were not
executed here. Cross-thread access guards are checked without claiming native
multithreaded application support.

## Source line accounting

| Category | Physical lines |
|---|---:|
| Runtime | 1168 |
| Development tests | 6267 |
| Examples | 98 |
| Tooling | 26 |
| Documentation/configuration | 385 |
| Total source | 7944 |

Counts include comments, docstrings, and blank lines. Generated verification
reports, line-count manifests, checksums, bytecode, and runtime artifacts are
excluded. No dependency source or planning documents are counted. The small
runtime is intentional; explicit regression matrices supply much of the
requested 7–9K-line repository size.

## Reproduce

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
python tools/check_size.py
pyrec record -o run.json examples/basic.py 3
pyrec replay run.json -o replay.json
pyrec-trace -o trajectory.json examples/basic.py 3
```

Run the native matrix before treating this intentionally incomplete foundation
as production-ready. Select a license and final package name before publishing.
