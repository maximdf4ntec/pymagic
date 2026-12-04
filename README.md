# pymagic

An initial working foundation for **record/replay** and **execution trajectories** for python programs.
Development tests verify the runtime; they are not a product test generator.

## Install and run

Python 3.11+ is the intended baseline. Runtime dependencies: standard library only.

```bash
python -m pip install -e .

# Console entry 1: recording and replay
pyrec record -o run.json examples/basic.py 3
pyrec replay run.json -o replay.json

# Console entry 2: trajectory generation
pyrec-trace -o trajectory.json examples/basic.py 3
```

Recording prints `REAL catalog lookup A1`; replay skips that real adapter call.
Both print the same computed total. The trajectory contains:

```text
process
  orders.main
    orders.total
      catalog.price
```

Without installation, set `PYTHONPATH=src` and use:

```bash
PYTHONPATH=src python -m pyrec record -o run.json examples/basic.py 3
PYTHONPATH=src python -m pyrec replay run.json -o replay.json
PYTHONPATH=src python -m pyrec.trace_cli -o trajectory.json examples/basic.py 3
```

These environment-variable prefixes are POSIX shell syntax. In PowerShell,
use `$env:PYTHONPATH = 'src'` first, or install the package normally.

## Mark application nodes

```python
from pyrec import node

@node(name='orders.total', category='business')
def total(price, quantity):
    return price * quantity
```

The decorator sets a `__pyrec__` function attribute and installs a wrapper.
Manual attribute assignment alone is not discovered in this foundation.
Node bodies run in every mode. Inputs/results, exceptions, parent IDs, task
IDs, semantic metadata, and timestamps appear in the trajectory.

## Capture external services through project adapters

```python
from pyrec import boundary

@boundary(operation='catalog.lookup')
def lookup(sku):
    return vendor_client.lookup(sku)
```

The adapter must be a project-defined Python function. Recording executes its
body. Replay matches operation plus bound parameters and restores its outcome
without executing the body. Nested boundaries are suppressed to avoid recording
both a high-level adapter and its internal implementation calls.

There is no vendor SDK/HTTP response codec yet. Return supported plain values
from the project adapter or use an explicit supported resource protocol.

## Programmatic sessions

```python
from pyrec import Session

with Session('record', output='record.json', project_roots=['src']):
    run_application()

with Session('replay', baseline='record.json', output='actual.json',
             project_roots=['src']):
    run_application()
```

Sessions are single-use, cannot nest, and do not support multithreaded access.
Without an active session, decorators and acquisition helpers pass through.

The CLI accepts Python script files, not arbitrary shell commands or module
launch forms. It saves CLI arguments and restores `sys.argv` and `sys.path`.
Its in-process runner does not restore imported-module state, cwd, environment,
filesystem state, randomness, time, or scheduling.

## Serial resource counters

```bash
pyrec record -o cursor.json examples/cursor.py
pyrec replay cursor.json -o cursor-replay.json
```

The example executes a query, fetches `(101,)`, then `(102,)`, then `None`.
Replay preserves those distinct outcomes using one counter across all methods
of that logical resource. It never substitutes the first row for every fetch.

```python
from pyrec import resource

cursor = resource(make_cursor, key='orders-cursor',
                  methods=('execute', 'fetchone', 'close'))
cursor.execute('SELECT id FROM orders')
first = cursor.fetchone()
second = cursor.fetchone()
cursor.close()
```

- Factories must be project-defined synchronous functions.
- Replay checks acquisition parameters and never calls the real factory.
- Generic resource keys must be unique and explicit within the session.
- Each operation verifies the next method and its exact typed arguments.
- Exceptions consume a counter; extra, reordered, or missing steps fail.
- Methods returning the original resource return its proxy instead.
- Independent resources can interleave differently.
- Same-resource overlapping awaits and cross-thread calls are rejected.
- Declare async methods with `async_methods=('read', ...)`.
- Async factories, arbitrary properties, child-resource acquisitions, native
  object identity, and transparent type compatibility are not implemented.
- Generic `with` support maps exit to `close` and never suppresses exceptions.
  Declare `__enter__` and `close` for that contract.

The original vendor object and class remain unmodified.

## Files

```python
from pyrec import open_file

with open_file('input.txt', encoding='utf-8') as stream:
    first = stream.readline()
    second = stream.readline()
```

Alternatively, inject an `open` wrapper into the launched script's globals:

```bash
pyrec record --capture-files -o files.json examples/files.py input.txt
pyrec replay files.json -o files-replay.json
```

A matched replay works after the original input is deleted. Matched writes do
not write their targets during replay. `builtins.open` is never modified.
The flag does not instrument `open` in imported modules, `io.open`, or Path
methods. Use explicit project adapters/open_file in those modules.

Repeated serial opens get acquisition ordinals. Two overlapping opens with
identical arguments require different explicit `resource_key` values.
File-descriptor integers, custom openers, arbitrary properties, and arbitrary
file/stream protocols are unsupported.

## Project-only patch scope

There is **no automatic source discovery** in this minimal version.
Only explicit project functions, aliases, and local resource proxies are used.
Dependency source is never scanned or modified.

`patch_binding(project_module, 'fetch')` temporarily replaces a direct callable
alias owned by a project module. For `from vendor import fetch`, that project
alias can be captured. Dotted traversal such as `vendor.fetch` is rejected.
For `import vendor`, write a project adapter instead of patching vendor globals.

Resolved project roots and conservative exclusions reject `.venv`, `venv`,
site-packages, vendor folders, and symlink escapes. These checks are scope
controls, not a security sandbox against hostile Python code.

## Matching, values, and minimal validation

Ordinary calls use operation plus normalized bound parameters. Signature
binding handles positional/keyword equivalence and default values. First
outcomes are reused for identical ordinary keys and occurrence counts are
validated. Differing observed outcomes set a `divergent` flag. Use resource
protocols when repeat calls must return different outcomes.

The typed JSON codec supports None, bool, int, float, str, bytes, list, tuple,
dict, set, and frozenset. Unsupported custom objects/cycles fail explicitly.
A fixed allowlist of common built-in exception types is supported; custom
exceptions and some library-specific exceptions are not. No pickle or repr
fallback is used. Shared references are reconstructed as equal value copies.

Programmatic `ignore={'operation': ['parameter']}` rules explicitly exclude
top-level ordinary parameters from matching. Raw payloads remain retained.
General result normalization and automatic nondeterminism stripping are deferred.
Protocol counters and arguments are never affected by ordinary ignore rules.

Completion validation checks root outcome, ordinary counts, acquired resources,
and resource-step exhaustion. `--allow-unused` relaxes ordinary counts only.
Marked outputs are captured but are **not automatically correctness-validated**.
Baseline review/promotion, custom validators, and learned behavior are deferred.
Selecting a recording as the replay baseline is the user's explicit choice.

## Artifacts and limitations

Each artifact has a format tag, launch metadata, root outcome, ordinary call
entries, resource sequences, flat events, and a nested `trajectory` view.
Values are tagged JSON. Output is an atomic whole-file replacement, not a
crash-recoverable event journal. The loader limits input to 64 MiB.
Incomplete and trace-only artifacts cannot serve as replay baselines.

Unhandled unsupported capture or protocol errors invalidate the run.
Caught replay misses still invalidate it; a later exit zero cannot hide them.
No real-call fallback, approval workflow, automatic test generation, grouping,
statistical learning, plugins, web tracing, or distributed tracing is included.

Uninstrumented I/O can still execute for real. This is not an I/O sandbox.
Credentials and PII can appear in artifacts. There is no redaction, encryption,
retention policy, or access control. Review before sharing or committing them.

## Development tests

```bash
python -m unittest discover -s tests -v
python tools/check_size.py
```

Install first or set `PYTHONPATH=src`. Tests need no network services or database.
`TEST_REPORT.md` gives actual results and environment limitations. The sandbox
cannot spawn processes or verify a native pip installation; native subprocess
tests and a CI matrix are included, not claimed as executed here.

## Layout

- `src/pyrec/`: runtime and two separate CLI entries.
- `examples/`: basic, cursor, files, and async applications.
- `tests/`: editable development regression tests.
- `docs/ARCHITECTURE.md`: implemented contracts and extension seams.
- `tools/check_size.py`: reproducible line-count check.
- `.github/workflows/tests.yml`: native Python test matrix.

The package name is provisional. Choose a project license before publishing;
see `LICENSE_PENDING.md`. This is a working foundation, not production-ready
coverage of the full requirements/design documents.
