# Technical Design: Python Recording, Replay, and Standalone Test Generation

**Status:** Revised technical design for review  
**Revision:** 2 — required resource counters and project-only discovery/patching  
**Basis:** Python Recording, Replay, and Test Generation Framework requirements, sections 1–24  
**Scope:** Synchronous and asyncio command-line Python programs  
**Working package name:** `pyrec` — illustrative only; availability and final naming are not established.

## 1. Design intent and decision status

This design turns the requirements into implementable components, interfaces, storage schemas, algorithms, and verification scenarios. API names and code examples describe the proposed contract; they are not an existing implementation.

### 1.1 Confirmed constraints

- Developers explicitly integrate and enable recording or replay.
- A run represents one process execution, initially driven by CLI arguments.
- Discovery scans only configured project-owned source and recognizes its external-library usage. It does not scan referenced/installed library implementations.
- Patches modify only project-owned bindings/functions/classes/eligible instances. Third-party modules, classes, and original objects remain unchanged; project-local wrappers and proxies expose intercepted boundaries.
- Integration handlers select their interception level.
- Custom targets are import-path functions/methods or methods on selected instances.
- Supported outcomes are return values and raised exceptions. Arbitrary state mutations are not reconstructed.
- Ordinary replay identity is operation plus normalized parameters, independent of global call order.
- Stateful protocols use logical resource identity plus a monotonic step counter; operation and normalized parameters must match the recorded expectation at that step.
- Ordinary duplicate calls may retain the first outcome plus an occurrence count or collect all. Stateful protocol steps always retain their own outcomes and match by per-resource counter.
- Each sequenced resource permits only serial, nonoverlapping use on its owning thread. Independent resources may interleave.
- Normalization applies to captured payloads; controlling nondeterministic execution is out of scope.
- Marked application nodes use function attributes with optional semantics.
- Trajectories are nested invocation trees, with concurrent async siblings supported.
- Human baseline approval is the default; automatic promotion is policy-driven.
- Generated tests are editable, standalone pytest files. They do not consume framework recordings or import this framework at runtime.
- Trajectory grouping, learned group-level correctness patterns, LLMs, web traffic, and release planning are excluded.

### 1.2 Proposed decisions

| Decision | Proposal | Status |
|---|---|---|
| Python baseline | Python 3.11+ initially; validate before implementation | Proposed |
| Core dependencies | Python standard library; optional integrations installed as extras | Proposed |
| Persisted format | Versioned manifest, append-only JSONL event journal, content-addressed JSON payloads | Proposed |
| Serialization | Tagged JSON plus explicit codecs; no generic pickle fallback | Proposed |
| Ordinary-call duplicate policy | First outcome plus occurrence count, for non-protocol operations only | Proposed |
| Stateful protocol policy | Per-resource step counter with exact operation/parameter verification and retained per-step outcomes | Required revision |
| Discovery and patch ownership | Project-only, with no external module/class/original-instance mutation | Required revision |
| Ordinary collect-all selection | Fail when outcomes differ unless a user selector is supplied; not used for declared protocols | Proposed |
| Baseline policy | Manual approval unless auto-promotion explicitly enabled | Confirmed |
| Unused interactions | Validation failure for approved baselines by default | Proposed |
| Internal mocks | External-only automatic mocking; explicit user-selected internal seams may follow | Proposed; broad internal mocking deferred |
| Root execution | Fresh Python worker process for managed record/replay commands | Proposed |
| Mark installation | Attributes plus startup/module-load wrapper installation | Proposed |

These proposals do not establish a release commitment or final integration compatibility matrix.

## 2. System boundaries

Three runtime paths must remain distinct:

1. **Recording:** execute real application code and dependencies while capturing supported observations.
2. **Replay:** execute real application code, replacing supported dependency outcomes from a selected baseline.
3. **Generated tests:** execute ordinary pytest code with explicit mocks and assertions. No recording store, replay runtime, handler registry, or framework import is required.

Observation files may be generation-time inputs. They are not generated-test runtime dependencies.

No mode provides an operating-system sandbox. Only supported boundaries visible through project-owned bindings are intercepted. Dependency-internal calls are not independently discovered or patched. Unsupported or missed I/O can execute for real. Normalization does not make branches, scheduling, retries, or generated values deterministic.

## 3. Component architecture

```mermaid
flowchart TD
    CFG[Configuration] --> DISC[Static discovery]
    DISC --> PLAN[Activation plan]
    REG[Handler registry] --> PLAN
    PLAN --> PATCH[Patch manager]
    MARK[Mark registry] --> PATCH
    PATCH --> APP[Application execution]
    APP --> CTX[Invocation context]
    CTX --> CAP[Capture and codecs]
    CAP --> JOURNAL[Event journal and payload store]
    CAP --> NORM[Normalization]
    NORM --> INDEX[Replay index]
    INDEX --> MATCH[Replay matcher]
    MATCH --> PATCH
    JOURNAL --> REVIEW[Approval policy]
    JOURNAL --> VAL[Validators]
    JOURNAL --> IR[Test generation IR]
    IR --> EMIT[Python AST emitter]
    EMIT --> TESTS[Standalone pytest files]
```

### 3.1 Suggested package structure

```text
pyrec/
  api.py                  # Session, marking, registration
  config.py               # Config loading and validation
  runner.py               # Parent CLI orchestration
  worker.py               # Fresh-process application execution
  discovery/              # Project source ownership, indexing, detectors
  instrumentation/        # Patch installation, import handling, contexts
  handlers/               # Protocols and integration implementations
  capture/                # Call snapshots, outcomes, exception codecs
  codecs/                 # Tagged value encoding and decoding
  normalization/          # Rules, canonicalization, provenance
  storage/                # Journal, blobs, manifests, atomic writes
  replay/                 # Ordinary lookup, resource sequences, counters, ownership
  validation/             # Built-ins and custom validator adapters
  approval/               # Policies and approval metadata
  generation/             # Selection, reconstruction, IR, AST emission
  cli.py
```

Dependencies point inward toward immutable models and protocols. The generator reads a finalized run view through a storage-reader interface; generated source must not depend on that reader.

## 4. Public integration API

### 4.1 Early startup integration

```python
from pyrec import Session

def main(argv=None):
    ...

if __name__ == '__main__':
    with Session.from_config('pyrec.toml'):
        raise SystemExit(main())
```

The session must start before application imports or invocations that must be intercepted. An embedded session cannot retroactively observe earlier imports or startup behavior. Its artifact records `capture_scope = embedded` and the actual recording start. Managed-worker execution provides the proposed complete-process launch contract, excluding the worker's own bootstrap.

### 4.2 Marking functions

```python
def calculate_total(order):
    ...

calculate_total.__pyrec__ = {
    'id': 'orders.calculate_total',
    'label': 'Calculate order total',
    'test': {'eligible': True},
}
```

An optional `mark(...)` helper may attach the attribute and register the callable. It does not change the requirement that semantic information resides in function attributes.

Attribute assignment alone cannot intercept calls. The patch manager must discover and wrap marked bindings before they are invoked. Supported initial discovery is module-level functions and methods on module-level classes after module initialization. Nested closures, dynamically assigned marks after installation, and already-escaped function references require explicit registration or are unsupported.

A proposed explicit registration call is `session.register_marked(callable, bindings=...)`. Late registration affects future reachable calls only.

### 4.3 Custom patch targets

```python
session.patch('myapp.gateway.submit', operation='gateway.submit')
session.patch_instance(
    project_owned_service, 'lookup',
    operation='customer.lookup',
    resource_key='primary-customer-store',
)
# Replace a project binding with a proxy; never modify the original vendor object.
session.wrap_binding('myapp.clients.customer_client', handler='customer-client')
```

The operation identifier must distinguish semantically different services. A receiver memory address is never a stable cross-run identifier. Users must register the intended project-owned instance or binding each run.

Direct external targets such as an installed package’s function or a method assigned on an original third-party instance are rejected. A handler may replace a project alias/factory/client binding with a wrapper that delegates to the unmodified original during recording and supplies replay behavior later.

For resource protocols, explicit resource keys or supported serial acquisition identities distinguish cursor/file/consumer instances. The per-resource step counter is separate from ordinary occurrence-count validation.

### 4.4 Configuration sketch

```toml
[session]
mode = 'record'
store = '.pyrec/runs'

[discovery]
application_roots = ['src']
excluded_roots = ['.venv', 'venv', 'vendor']
# Dependency and standard-library source scanning is never enabled.

[replay]
on_missing = 'error'
ordinary_duplicates = 'first'
protocol_matching = 'resource_sequence'
on_unused = 'error'

[approval]
mode = 'manual'

[[normalization.rules]]
operation = 'payments.create'
view = 'parameters'
path = '/request/request_id'
action = 'ignore'
```

Configuration syntax, path syntax, and option names are proposals. Unknown options must fail validation rather than be silently ignored. Effective config and its digest are persisted.

## 5. Execution lifecycle

### 5.1 Managed launcher

Proposed commands:

```text
pyrec record -- python -m myapp --input orders.json
pyrec replay RUN_ID
pyrec approve RUN_ID
pyrec validate RUN_ID --validator myapp_checks:validate_orders
pyrec generate RUN_ID --node orders.calculate_total --output tests/generated
```

The launcher supports Python script and `-m` module forms only initially, not arbitrary shell syntax, pipelines, native executables, or arbitrary console-script reconstruction.

The parent captures a launch specification and starts a fresh worker with the selected Python environment. The worker:

1. Validates configuration and the launch specification.
2. Loads handler registrations and discovers candidate integrations.
3. Creates the run root, enforces project ownership, and installs project-local patches and project-module-load instrumentation.
4. Sets application `sys.argv` and invokes the script/module using controlled `runpy` dispatch.
5. Captures the root outcome, finalizes pending records, runs applicable validators, and closes the artifact.
6. Restores patches on orderly completion and exits with a documented status.

A launch specification includes script/module identity and CLI arguments. Working directory may be recorded as diagnostic launch metadata; its files and environment are not snapshotted or restored. The runner must preserve the ordinary import/path behavior of the selected invocation form as closely as supported and test that behavior explicitly.

### 5.2 Completion and termination

`SystemExit(0)` is a successful process outcome, not an exception failure. Nonzero `SystemExit`, unhandled exceptions, interrupts, and forced termination receive distinct root outcome codes. Invocation wrappers use `finally` cleanup and propagate `BaseException` subclasses without converting cancellation or interrupts into ordinary return values. Cancellation is not promised as a replayable protocol.

If a worker exits without finalization, the parent marks the run incomplete. The journal remains readable up to the last valid record. Incomplete runs cannot be promoted by the proposed default policy. Detached tasks without terminal events remain incomplete invocations.

A replay timeout can terminate a stuck process, for example when an ordinary, non-protocol polling call under first-outcome replay keeps returning `pending`. Declared protocol sequences instead consume each recorded state and fail on exhaustion. A supervisor timeout is a failure bound, not deterministic execution control. Its value is user-configurable, with no numerical default specified here.

## 6. Static discovery

### 6.1 Project source inventory and ownership

Enumerate Python source only under configured project-owned roots. Resolve real paths before checking ownership. Exclude virtual environments, site-packages, standard-library files, vendored third-party code, and links resolving outside approved roots. Repository ancestry alone is insufficient to prove ownership.

For monorepos or editable installations, explicit roots may include genuinely project-owned source elsewhere. A module that only re-exports an external object owns its local binding, not the original object. Roots and exclusions form an ownership policy used both by discovery and patch installation.

Do not recursively follow imports, inspect installed distribution file lists, or parse referenced library source. Optional distribution version metadata may be consulted for compatibility without opening dependency implementations. Cache keys include project source digests, root/exclusion policy, Python version, and detector/handler versions.

### 6.2 Detector pipeline

For each eligible project source file:

1. Parse its AST without executing it.
2. Identify imports, aliases, known function calls, recognizable client/resource factories, and project wrappers.
3. Apply handler rules to that project-side usage.
4. Build eligible project-binding patch candidates.
5. Reject candidates requiring external mutation or unresolved ownership.

The activation plan records the project source location, binding owner, external integration identity, proposed wrapper/proxy, compatibility result, and ownership proof. No user-facing discovery report is required; unsupported coverage and installation errors still receive diagnostics.

A transitive dependency not referenced through a supported project boundary is not discovered by walking that dependency. Capturing the outer project-visible call may be sufficient, but the tool must not claim internal integration coverage.

### 6.3 Activation and conflicts

Available handlers activate automatically at eligible project-owned bindings. One binding has one owner unless explicit composition is supported. Conflicts fail instead of patching a lower-level library global.

Discovery cost is proportional to selected project source and detector work, not the size of installed source trees. Instrumentation may be deferred until the owning project module is initialized. Import hooks must not instrument external modules or inspect their source.

## 7. Project-local patch installation and restoration

### 7.1 Ownership-checked patch records

Every patch records the project owner, binding name, original local value/descriptor, replacement, handler, ownership evidence, and restore action. Revalidate ownership at installation and restoration; an import alias is not permission to mutate the aliased object.

Supported forms include:

- Replacing a project module’s imported function alias.
- Replacing a project module’s external-module alias with a project-local module proxy.
- Wrapping a project-owned adapter function or method.
- Replacing a project constructor/client binding with a factory or object proxy.
- Adding a project global override for a builtin used in that module, without modifying the shared builtin.
- Patching eligible project-defined classes/instances without mutating an external base class.

Sync/async interface and descriptor behavior must be preserved for declared supported cases. External instances must be wrapped, not assigned patched attributes. Slotted/project instances without a writable target require a project binding proxy or an explicit unsupported result.

### 7.2 Binding examples and forbidden patches

| Project usage | Allowed installation | Forbidden installation |
|---|---|---|
| `from requests import get` | Replace `myapp.module.get` | Replace `requests.get` |
| `import requests` | Replace `myapp.module.requests` with a local proxy | Assign `myapp.module.requests.get` while it still points to the shared module |
| `client = VendorClient(...)` | Wrap the project factory/binding and return a proxy | Monkeypatch `VendorClient` in the vendor package or mutate the original client |
| `open(path)` | Inject/replace `myapp.module.open` with a local wrapper | Replace `builtins.open` |
| `cursor = connection.cursor()` | Project-local connection proxy returns cursor proxy | Patch the driver cursor class |

Independent project aliases must each be instrumented when eligible. Wrapping one alias does not capture references that escaped earlier. Identity-checked rebinding avoids replacing unrelated assignments.

### 7.3 Project-module load hooks

The import observer delegates normal loading unchanged and installs wrappers only for project-owned modules after initialization. Registering the observer is runtime infrastructure; it must not replace or instrument dependency/standard-library functions, loaders, or module code. Any loader wrapper applies only to an approved project module.

Calls executed during module initialization before post-load installation may be missed. Use explicit early registration or a project adapter for such cases. No rewriting of external source or bytecode is permitted. Late dynamic bindings require explicit registration if the detector cannot identify them.

### 7.4 Proxies and returned resources

A local proxy delegates unsupported ordinary attributes to the untouched original only when the handler’s support contract allows it. In replay, an unsupported operation on a resource must fail rather than silently invoke a live resource. Special methods such as context-manager entry/exit and iteration require explicit proxy implementations; `__getattr__` alone is not sufficient.

Factories must return a fresh proxy per acquired resource. They must not reuse the first live cursor/file/consumer object as a cached ordinary outcome. A resource descriptor is replay metadata, not a serialized live handle.

Proxies may not preserve exact type identity, `isinstance` behavior, native-extension expectations, or object identity. A handler must reject unsupported consumers or require a higher-level project adapter rather than patch the vendor implementation to overcome those limitations.

### 7.5 Session constraints and cleanup

One active patch-owning session per process is the proposed initial limit. Restore project bindings in reverse order, deleting temporary globals/instance overrides that did not originally exist. Detect application rebinding conflicts and do not blindly overwrite them. External object/module/class dictionaries must remain unchanged throughout.

### 7.6 Internal-I/O suppression

Framework storage is outside the project patch scope. A context-local guard additionally prevents framework work that calls through an instrumented project boundary from recursively recording itself. It covers framework work only, never actual application execution. Do not spawn application tasks under that guard.

Nested wrapper suppression may prevent duplicate observations of the same project-visible operation. It must not hide supported resource steps or unrelated application calls.

## 8. Integration handler and codec contracts

### 8.1 Handler interface

Illustrative structural protocol:

```python
class IntegrationHandler(Protocol):
    id: str
    version: str

    def detectors(self) -> Sequence[Detector]: ...
    def compatibility(self, environment: Environment) -> SupportResult: ...
    def patch_specs(self, discovery: DiscoveryContext) -> Sequence[PatchSpec]: ...
    def describe_call(self, call: BoundCall) -> OperationCall: ...
    def matching_spec(self, call: OperationCall) -> MatchingSpec: ...
    def resource_descriptor(self, result: object, context: CaptureContext) -> ResourceDescriptor | None: ...
    def capture_return(self, value: object, context: CaptureContext) -> EncodedValue: ...
    def restore_return(self, payload: EncodedValue, context: ReplayContext) -> object: ...
    def capture_exception(self, exc: BaseException) -> EncodedException: ...
    def restore_exception(self, payload: EncodedException) -> BaseException: ...
```

`OperationCall` contains operation ID, logical parameters, project binding identity, source location, and matching mode. For ordinary calls, relevant service scope is encoded within operation/parameters. For protocol calls, resource identity and monotonic step are explicit structural matching fields. `MatchingSpec` declares `ordinary` or `resource_sequence`; `ResourceDescriptor` describes acquisition identity, protocol type, and supported lifecycle. Handlers must not silently classify a multi-step cursor/file/consumer as first-outcome ordinary replay.

Restoration must not require invoking the real service. A handler must reject codecs whose decode path performs external I/O unless that behavior is explicitly user-defined and accepted outside the default replay contract.

### 8.2 Boundary design examples

These are design examples, not an initial support commitment:

| Category | Possible boundary | Main complication |
|---|---|---|
| HTTP client | Project-bound client/function proxy | Preserve completed nonstreaming response interface |
| SQL DB-API | Project-bound connection/cursor proxies with per-resource sequences | Execute/fetch/end-of-data/close outcomes; never patch driver classes |
| Filesystem | Project-local open/helper wrapper returning a file proxy | Read/write/seek/close sequences; no builtins or external handle mutation |
| Cache | Logical get/set operations | Key encoding, expirations, return types |
| Cloud SDK | Logical service operation | Service scope, typed responses, pagination |
| RPC | Unary request/response | Message codecs and status exceptions |
| Queue | Project-visible producer/consumer proxy | Stateful receive/ack sequences require resource counters; ordinary publish can remain identity-based |

A project-local `open` wrapper must return a protocol-aware proxy to support file operations. A cursor proxy must capture execute and supported fetch/close operations separately, retaining each step’s outcome. Handlers must implement their declared resource protocol or choose a higher project boundary. Cursor, file, and queue support does not imply arbitrary streaming protocols.

### 8.3 Snapshot timing

Capture arguments immediately before application invocation; capture return values or exceptions immediately afterward. Snapshot encoding must not retain references that can later mutate and silently change historical observations. Consuming generators, reading streaming bodies, evaluating arbitrary properties, or calling arbitrary `repr()` methods is not a valid generic snapshot strategy.

Only registered codecs inspect custom object state. Unsupported values result in a capture error. No general heap or receiver-state snapshot is proposed.

### 8.4 Value encoding

Tagged JSON distinguishes Python types. Proposed built-ins:

- `none`, `bool`, `int` encoded as decimal text when needed, `float` with explicit finite/nonfinite representation.
- `str`, `bytes` using base64, `list`, `tuple`.
- Dictionaries as ordered pairs of encoded keys and values.
- Sets/frozensets encoded with a documented stable ordering.
- Opt-in standard codecs for datetime, date, Decimal, and Path.

Custom objects require a registered codec with ID and version. Cycles and shared-reference identity are unsupported initially unless a dedicated codec handles them; repeated equal values do not imply preserved Python object identity.

`ExceptionCodec` covers a documented allowlist of common exception types and handler-specific exceptions. Type name, encoded constructor arguments, selected supported attributes, and diagnostic traceback text may be captured. Replaying original traceback frames or arbitrary exception object identity is not supported. Unsupported exception reconstruction is an explicit error, never a silently equivalent generic exception.

No pickle fallback is proposed because it weakens portability and makes unsupported object reconstruction appear to work. This is an encoding decision, not a comprehensive security subsystem.

## 9. Normalization and canonical identity

### 9.1 Two representations

Every supported captured payload has logically separate representations:

1. **Raw replay representation:** typed data needed to reconstruct supported application behavior.
2. **Normalized comparison representation:** derived data for matching, validators, and analysis.

Normalization is applicable to all application payload views, including root arguments, node arguments/results, dependency arguments/results, and exception data. Raw retention is intentional: applying normalization to all data does not mean destructively deleting the only replayable copy. This resolves the information-loss issue in NORM-05.

Structural fields such as invocation IDs, logical resource IDs, step counters, and blob references are not passed through application-payload normalization rules. Timing can have a normalized analytical view without losing the raw interval metadata required to represent overlap.

### 9.2 Rule contract

```python
class NormalizationRule(Protocol):
    id: str
    version: str

    def applies(self, context: PayloadContext) -> bool: ...
    def transform(self, value: EncodedValue, context: PayloadContext) -> EncodedValue: ...
```

Rules execute in explicit configured order. Each transformation records rule provenance. The same effective rules and versions are used on baseline and replay data. Rules must be deterministic and must not mutate the raw representation.

Initial actions may include ignore-field, constant placeholder, path-prefix replacement, and user function. Broad automatic stripping of UUID-looking strings or timestamps is not a default. No cross-call ID relationship inference is proposed. If normalization collapses different identities, duplicate/collision diagnostics apply.

User functions are trusted application code. Their identity includes an explicit version or source digest where obtainable; a stable import path alone does not prove the implementation is unchanged.

### 9.3 Binding and canonicalization

For ordinary callables with reliable signatures, bind positional and keyword arguments and apply defaults before encoding. This makes equivalent calls such as `f(1, b=2)` and `f(a=1, b=2)` share logical parameters. Do not suppress binding failures. Handlers with dynamic or native signatures supply their own parameter schema.

Generic custom methods cannot simply drop `self`. The user must provide a receiver/resource key or codec when instance state affects operation identity.

For ordinary calls, canonical identity bytes contain a versioned envelope of operation ID and normalized typed parameters. Parameter names are serialized in schema order; dictionary value order is preserved by default because Python dictionaries can carry meaningful insertion order. An explicit normalization rule may treat selected maps as order-insensitive. Bool, int, bytes, and str remain distinct.

```text
identity_bytes = canonical_encode({
    identity_version,
    operation_id,
    normalized_parameters
})
lookup_key = SHA256(identity_bytes)
```

Hash lookups must verify stored canonical identity bytes before treating a candidate as equal. This guards against digest collisions and index corruption.

Protocol lookup uses `(resource_id, step_index)` and verifies the expected operation plus normalized typed parameters at that location. Do not search ahead for a later matching call. Resource identities and counters are structural: normalization cannot strip, merge, or renumber them.

### 9.4 Configuration compatibility

Replay checks format, handler codec, and normalization compatibility. A changed normalization config must not silently reuse old keys. The user either re-records or explicitly rebuilds a derived index from retained raw payloads. Automatic migration across arbitrary handler/code changes is out of scope.

## 10. Invocation context and event model

### 10.1 Context variables

Use `contextvars.ContextVar` for current invocation, session, internal-capture guard, and nested-boundary suppression. Do not use one process-global stack.

At node entry:

1. Read inherited parent invocation, or use the process root.
2. Allocate a new invocation ID.
3. Record `invocation.started` with the parent and payload references.
4. Set the invocation context using a token.
5. Execute or await the actual callable.
6. Record returned/raised outcome.
7. Reset the context token in `finally`.

An async wrapper captures its active invocation when the coroutine is actually executed, not merely when a coroutine object is constructed. Task creation inherits context under normal asyncio behavior. Awaiting a coroutine from another context follows its actual execution context.

### 10.2 Task metadata

Assign run-local task IDs using a weak-reference task registry. They are structural metadata, not cross-run matching identifiers. A child task can retain a parent ID even after that parent's end event. Store parent references rather than assuming child time intervals must fit strictly within parent intervals.

Thread execution is not supported merely because some context variables can be copied into threads. `asyncio.to_thread` and executor activity must be documented as outside supported tracing guarantees.

### 10.3 Event schema

```json
{
  "schema_version": 1,
  "event_seq": 42,
  "event_type": "invocation.started",
  "run_id": "run-...",
  "invocation_id": "inv-...",
  "parent_id": "inv-root",
  "node_kind": "external",
  "operation_id": "http.client.request",
  "task_id": "task-2",
  "monotonic_ns": 12345678,
  "raw_parameters_ref": "sha256:...",
  "normalized_parameters_ref": "sha256:...",
  "matching_mode": "ordinary",
  "lookup_key": "sha256:..."
}
```

A terminal event references the same invocation ID and includes outcome kind, raw/normalized outcome references, and timing. Protocol invocation events additionally include `resource_id`, `protocol_id`, and zero-based `step_index`. Acquisition and closure events describe resource lifecycle. `event_seq` remains journal ordering, not a global replay order; `step_index` is the required local protocol order.

### 10.4 Duplicate occurrences

Every actual invocation emits structural events. First-outcome deduplication applies only to ordinary-call retained payloads and replay entries, not tree nodes or protocol outcomes. On later calls, compute normalized outcome digests transiently to detect distinct outcomes. Retain the first raw outcome plus counts under first mode; later differing payloads need not be retained, but `multiple_outcomes_observed` and unique normalized outcome digest/count summaries must be recorded.

An ordinary first-mode run may therefore lack full per-occurrence outputs for repeated ordinary calls. Any validator or generator needing those outputs must declare insufficient evidence or require ordinary collect-all mode. Protocol steps always retain their own outcome references. Content-addressed storage may share identical payload blobs, but never remove a resource step or replace a later differing outcome with the first.

## 11. Persistence and finalized views

### 11.1 Proposed layout

```text
.pyrec/runs/<run-id>/
  manifest.json
  events.jsonl
  payloads/<sha256>.json
  replay-index.json        # Ordinary lookup entries and per-resource sequence index
  approval.json
  validation.json
```

The event journal and payload files are primary evidence. Replay index and trajectory views are derived and rebuildable. Normalized values may be stored alongside raw references or as separate payloads.

### 11.2 Manifest

Manifest fields include schema version, run identity, mode, launch specification, capture scope, Python/environment diagnostics, start/end state, config digest, handler and codec versions, normalization version/digest, root outcome, capture errors, and completeness. Capturing diagnostic environment information does not promise environmental restoration.

### 11.3 Write protocol

- Write immutable payloads to temporary files and rename after completion.
- Append complete JSONL events with monotonically increasing sequence numbers.
- Record a completion marker only after final validation of required references.
- Replace finalized metadata atomically where supported.
- Flush at configurable checkpoints; per-event fsync is not required by this design.

On recovery, ignore a truncated final JSONL line, reject malformed earlier events, and flag missing payload references. A lost tail is an incomplete run, not a complete run with fewer calls. Recovery is best effort; exact crash-durability guarantees require later platform-specific testing.

### 11.4 Reading and indexing

Build in-memory maps of invocation ID to node, ordinary lookup key to replay entry, and logical resource ID to its ordered step records. Resource records include acquisition descriptor, protocol ID, expected total steps, terminal/closure state, and completeness. For very large runs, a disk-backed index may be added later without changing the logical contract. No unlimited-memory scalability claim is made. Journal storage is O(number of events); payload storage depends on deduplication and capture mode.

## 12. Replay algorithms and resource state

### 12.1 Dispatch by declared matching mode

```text
intercept(project_boundary_call):
    verify_project_binding_or_owned_proxy()
    op, params, matching_mode = handler.describe_call(call)
    raw = encode(params)
    normalized = normalize(raw, parameter_context)
    if matching_mode == ordinary:
        return replay_ordinary(op, normalized)
    if matching_mode == resource_sequence:
        return replay_resource_step(resource, op, normalized)
    fail_unsupported_mode()
```

Each replay invocation has a new run-local invocation ID and tree position. Global tree order does not select dependency outcomes. Resource step order is intentionally a local matching constraint.

### 12.2 Ordinary first-outcome mode

Lookup by operation plus normalized parameters, verify canonical identity bytes, return the first retained outcome, and increment the observed occurrence count. The count is for validation; it does not select among ordinary outcomes. Optional immediate count ceilings remain count validators.

If ordinary calls originally had different outcomes, expose reduced fidelity. The proposed promotion policy requires acknowledgement. Users may collect all or declare an appropriate explicit sequential scope when the operation is inherently stateful. A protocol handler cannot inherit ordinary-first semantics merely because it is the session default.

### 12.3 Ordinary collect-all mode

Retain all ordinary outcomes. Equivalent outcomes can reuse one; otherwise fail with an ambiguity error unless an explicit selector is configured. First/round-robin/custom selectors have no correspondence guarantee for unsequenced ordinary calls. This limitation does not apply to protocol steps, whose counters provide correspondence.

### 12.4 Resource identity and acquisition

`ResourceDescriptor` contains protocol ID, logical resource ID, parent acquisition identity, acquisition operation/parameters, supported operations, and lifecycle metadata. Memory addresses, task IDs, and process-global scheduling order are not replay identities.

Resource IDs are rebound through one of:

1. An explicit user/handler semantic resource key.
2. A nested acquisition at a known step of an already identified owner resource, such as connection step 3 creating a cursor.
3. A serial acquisition ordinal for a given acquisition key within an unambiguously identified project owner/scope. This is permitted only with a declared serial acquisition contract, not guessed from concurrent arrival order.

Distinct keys can be acquired in different interleavings. Indistinguishable concurrent acquisitions must fail or require explicit resource keys. A returned resource is always a fresh proxy with its own sequence state, even when its acquisition arguments equal an earlier acquisition.

### 12.5 Resource runtime state

```text
ResourceState
  logical_resource_id
  protocol_id
  acquisition_descriptor
  owner_thread_id           # Runtime ownership check, not persisted identity
  next_step = 0
  busy = false
  lifecycle: open | closed | failed
  expected_steps[]          # Replay only

ProtocolStep
  step_index
  operation_id
  raw_parameters_ref
  normalized_parameters_ref
  outcome_kind
  raw_outcome_ref
  normalized_outcome_ref
  lifecycle_transition
  invocation_id
```

The counter spans the resource’s whole lifetime and all supported methods. It does not reset per method, after execute, after seek, or after an application-visible exception. Reopening/acquiring a new resource creates a new identity and counter. The handler describes lifecycle transitions; for example, a failed close does not imply the resource became closed.

### 12.6 Recording a protocol step

1. Require the owning thread and `busy == false`; reject overlaps rather than enqueue them.
2. Encode parameters and verify that the operation is supported. A pre-call framework capture error invalidates recording and does not pretend a real protocol operation occurred.
3. Reserve the next step, increment the counter, set busy, and emit the start event.
4. Invoke or await the real method on the untouched original resource exactly once.
5. Persist that step’s return value or exception and any lifecycle transition.
6. Clear busy in `finally`.

Once the real operation is attempted, its step remains consumed even if it raises. An incomplete/cancelled operation that cannot be captured faithfully makes the resource/run incomplete; it is not retried automatically. Each retained step has its own outcome reference. Identical blobs can share storage, but step records cannot be collapsed.

### 12.7 Replaying a protocol step

```text
replay_resource_step(resource, op, normalized_params):
    require_current_thread(resource.owner_thread_id)
    require_not_busy(resource)
    require_valid_lifecycle(resource, op)
    step = resource.expected_steps[resource.next_step]
    if no step: fail_extra_protocol_call()
    if op != step.operation or normalized_params != step.normalized_parameters:
        fail_protocol_mismatch_without_searching_ahead()
    verify_step_outcome_decodable()
    resource.busy = true
    resource.next_step += 1
    try:
        observe_step_and_apply_recorded_transition(step)
        if step.outcome_kind == exception:
            raise restore_recorded_exception(step)
        return restore_recorded_result(step)
    finally:
        resource.busy = false
```

An async proxy exposes an awaitable operation; the same reservation and busy-guard rules apply if decoding or handler work suspends. A framework mismatch fails the session and does not consume an expected step; a matched recorded application exception consumes its step. Do not silently retry mismatches or search later steps.

Same-resource operations cannot be multithreaded. The owner-thread check rejects cross-thread use even when calls happen not to overlap. Serial access by different tasks on the same supported event-loop thread is allowed, but overlapping awaits on the resource are rejected. Different resources may execute concurrently.

### 12.8 Cursor example

| Resource | Step | Operation | Parameters | Outcome |
|---|---:|---|---|---|
| cursor-A | 0 | execute | SQL and bindings | Supported execute result/self-reference |
| cursor-A | 1 | fetchone | none | `(101,)` |
| cursor-A | 2 | fetchone | none | `(102,)` |
| cursor-A | 3 | fetchone | none | `None` |
| cursor-A | 4 | close | none | `None`, transition to closed |

Execute methods that return the cursor itself require a resource-reference outcome codec resolving to the existing proxy, not a copied or serialized native cursor. An exception at a fetch step similarly has its own slot; a following permitted operation uses the next counter.

File `read/seek/write/close` and queue `receive/ack/close` follow handler-defined resource sequences. Shared transaction or consumer state may require the handler to choose a connection/session-level sequence rather than treat all child objects as independent. The handler must document that scope; unsupported cross-resource causal constraints are not inferred automatically.

### 12.9 Mismatch and completion policy

Ordinary misses default to error. Explicit real-call or substitute callbacks may be offered for ordinary calls and mark replay as not fully isolated. They do not approve new evidence.

Protocol misses, reordered calls, extra steps, or unsupported methods fail immediately by default. Generic real-call fallback is not safe for a virtual replay cursor/file/consumer and is rejected unless a handler explicitly defines coherent state transfer. No such state-transfer mechanism is included initially.

At closure/final validation, verify every required protocol step was consumed and lifecycle expectations hold. Ordinary unused-call/count validation remains separate. Independent resource sequences impose no process-wide order. Resource matching does not control time, randomness, or task scheduling.

## 13. Validation design

### 13.1 Immutable validator input

Expose read-only logical views rather than storage internals:

```python
@dataclass(frozen=True)
class ValidationContext:
    baseline: RunView | None
    actual: RunView
    selected_nodes: tuple[InvocationView, ...]
    config: Mapping[str, object]

def validate_order_totals(context: ValidationContext):
    for node in context.selected_nodes:
        if node.node_id == 'orders.calculate_total':
            assert node.normalized_result['amount'] >= 0
```

Illustrative accessors may decode tagged values into supported plain Python values. The contract must clearly distinguish raw and normalized access. User functions can return no value for success, raise `AssertionError` for validation failure, or return a structured result. Unexpected exceptions are validator errors, not application failures. Validators run outside active application capture under the internal-operation guard.

### 13.2 Result schema

```text
ValidationResult
  validator_id
  status: PASS | FAIL | INCONCLUSIVE | ERROR
  severity
  baseline_refs[]
  actual_refs[]
  expected / actual / differences
  normalization_rule_ids[]
  message
```

Assertion logic must not be silently suppressed. An error in a required validator fails validation. Inconclusive results block automatic promotion under the proposed policy when the validator was required.

### 13.3 Built-in families

| Validator | Algorithm | Limits |
|---|---|---|
| Return comparison | Compare selected actual node outputs to approved normalized expectations | Needs unambiguous correspondence or explicit aggregate comparison |
| Exception comparison | Compare outcome kind, supported exception type and normalized data | Does not compare live traceback objects |
| Request comparison | Verify observed operations/parameters against expected identity set and configured field rules | Ignored fields are not validated |
| Required/forbidden calls | Required baseline keys and explicitly forbidden operation/key predicates | Absence in a recording is not proof of a universal prohibition |
| Count comparison | Compare ordinary occurrence counts and per-resource consumed/expected steps | Ordinary deduplication never collapses protocol steps |
| Ordering | Check configured ancestor/nonoverlap constraints; protocol order is already enforced during lookup | No global total-order inference for independent siblings/resources |
| Schema/type | Validate tagged shape and type or explicit schema | One sample yields a candidate shape, not an invariant |

Return values of replayed dependencies are supplied by the replay engine. Comparing those supplied values to themselves is an integrity check, not independent evidence that the application is correct. Application-node outcomes and meaningful interaction expectations provide the regression signal.

### 13.4 Node correspondence

Invocation IDs and task IDs differ between runs. Automatic node outcome comparison uses explicit node ID plus normalized node parameters and, where unambiguous, structural parent path. This is validator correspondence, not external replay lookup.

For repeated indistinguishable node invocations:

- If sufficient per-occurrence data exists, an explicit multiset comparison may verify observed outcome multiplicities.
- Otherwise produce an inconclusive correspondence result or require a custom validator.
- Do not silently pair nodes by wall-clock order or task ID.

If a parameter normalization collapses distinct cases, validators must disclose that reduced distinction. Global grouping of multiple trajectories remains out of scope.

### 13.5 Root behavior

Automatic root validation can compare successful versus failed completion, supported root exception, and exit status. Command-line programs do not have a meaningful arbitrary return value after process exit; `SystemExit` handling must not confuse process status with a function result. Capturing or asserting stdout/stderr is not a mandatory requirement and is not part of the initial automatic oracle.

## 14. Baseline promotion

### 14.1 State model

```text
candidate -> approved_manual
candidate -> approved_policy
candidate -> rejected
```

Completeness and capture validity are separate artifact properties. Approval metadata records source artifact digest, decision type, policy digest or reviewer label, time, and reason. Mutating evidence after approval invalidates the approval digest. This integrity check is not an access-control system.

### 14.2 Policy interface

Policies combine explicit predicates with `all`/`any` composition. The library does not evaluate arbitrary expression strings with `eval`. A user Python predicate can be registered by import reference.

Example proposal:

```toml
[approval]
mode = 'automatic'
require_complete = true
require_no_capture_errors = true
allowed_exit_codes = [0]
require_validators = ['orders.nonnegative_total']
allow_known_ambiguous_outcomes = false
```

Successful exit is a selectable condition, not the library's definition of correctness. Automatic promotion is disabled unless configured. The default manual path also displays fidelity issues so the user knows what is being approved.

## 15. Standalone generation architecture

### 15.1 Inputs and outputs

Generation inputs:

- A selected run and optional node/root selection.
- Approval metadata and evidence quality.
- Code locator and patch-binding information.
- Codecs that can emit standalone Python constructions.
- User factories, fixtures, and optional assertion helpers.

Outputs:

- Python pytest source files.
- Optional ordinary Python helper or `conftest.py` files.
- A generation report listing generated cases, dependencies, evidence, and unsupported cases.

The report may refer to a run ID for provenance. Tests must not read that run by ID. No fixture cassette, recording directory, framework runtime, or generated general-purpose replay engine is part of execution.

### 15.2 Selection

Accept explicitly selected eligible marked nodes or a supported root. If no selection is provided, propose generating candidates for all eligible reconstructible marked nodes, with duplicate elimination only for exactly identical test IR. This is not trajectory grouping or learned behavior classification.

A regression label records test purpose. A boundary classification records unit versus integration. A marked function that calls several real internal collaborators is not automatically an isolated unit. Without approved internal seams, label it integration-style when its boundary cannot be isolated.

### 15.3 Reconstruction registry

Generation needs a separate emitter contract from replay decoding:

```python
class ValueEmitter(Protocol):
    def supports(self, value: EncodedValue) -> bool: ...
    def emit(self, value: EncodedValue, context: EmitContext) -> ast.expr: ...

class ConstructionProvider(Protocol):
    def plan(self, subject: Subject, observation: InvocationView) -> ConstructionPlan: ...
```

A replay codec can restore an object through framework code yet lack a standalone emitter. Generation must reject that case unless a user constructor or fixture is supplied. Constructors must not be invented by guessing a class's initialization semantics.

Fixtures are emitted as explicit test parameters or imports from user-owned test code. User fixture code is a declared dependency, not silently copied introspection output. The generator never executes arbitrary constructors just to see whether they work during planning.

### 15.4 Test intermediate representation

```text
TestCaseIR
  name
  purpose
  boundary_kind
  subject_locator
  async_strategy
  imports[]
  fixture_dependencies[]
  construction_steps[]
  invocation_args / invocation_kwargs
  mocks[]
  resource_fakes[]         # Per-resource finite protocol expectations
  assertions[]
  provenance
  limitations[]

MockIR
  patch_binding
  callable_kind: sync | async
  input_cases[]
  outcome_expression | exception_expression
  count_expectation
  argument_assertions[]

ResourceFakeIR
  resource_identity
  project_factory_or_fixture_binding
  supported_protocol
  initial_state_provider
  expected_steps[]        # Operation, parameters, result/exception, transition
  exhaustion_assertion

AssertionIR
  family
  actual_expression
  expected_expression
  comparison_expression
  origin: approved_observation | user_rule | candidate_observation
```

The IR is generation-time data. It is not shipped as a runtime test interpreter.

### 15.5 Pipeline

1. Load and validate the selected evidence.
2. Identify the subject and actual test boundary.
3. Verify input reconstruction and receiver/fixture availability.
4. Extract relevant external descendants and their resource steps, excluding unrelated process activity.
5. Verify that relevant child tasks and dependencies completed within an interpretable test scope.
6. Resolve patch locations where the subject actually looks up each dependency.
7. Build ordinary mocks and per-resource sequence fakes with explicit expected calls/outcomes.
8. Select meaningful assertions on subject output and interactions.
9. Apply evidence quality and ambiguity checks.
10. Emit Python AST, render source, and compile for syntax validation.
11. Emit test dependency and limitation report.
12. Optionally run tests only when the user explicitly requests execution.

Compilation validates syntax, not test correctness. Actually executing generated tests can run application code and real I/O if coverage is incomplete; it is not an automatic harmless validation step.

## 16. Mock and assertion emission

### 16.1 Patch the lookup location

Use only an eligible project-owned lookup binding. If `orders.py` does `from gateway import fetch`, patch `orders.fetch`. If it uses `import gateway`, replace `orders.gateway` with a test-local proxy; patching `orders.gateway.fetch` would mutate the shared external module and is forbidden. Apply the same ownership policy as runtime instrumentation. If no safe binding can be established, require a project adapter or user override within the allowed scope.

Prefer `unittest.mock.patch` and `AsyncMock` on validated project-owned bindings. Use pytest’s `monkeypatch` only on project-owned targets. Never modify original third-party instances; replace project bindings with ordinary local test fakes. Do not mock the subject under test.

### 16.2 Finite behavior, not a replay runtime

For one dependency outcome, emit a literal `return_value` or `side_effect` exception. For multiple distinct argument cases, emit a small ordinary Python side-effect function with explicit argument branches and a failure on unexpected inputs. This is a finite mock implementation for one test, not a generic cassette loader or matcher.

For ordinary calls, repeated same-key differing outcomes remain ambiguous without an explicit policy. For declared stateful protocols, generation uses the recorded resource sequence: emit a fresh ordinary Python fake per resource with a step counter, explicit expected method/parameters, and each step’s result or exception. Each method checks and advances the same counter. It must reject extra/reordered calls and assert exhaustion at teardown. Separate per-method side-effect lists alone cannot enforce cross-method protocol order.

These fixtures embed only the selected test’s finite behavior and require neither the framework nor recording files. Resource-reference outcomes return the same local fake where required. If resource construction, scope, or acquisition correspondence is unresolved, generation fails with a diagnostic rather than silently applying first-outcome replay.

When a selected node receives a resource already partly consumed by its caller, the generator needs a user fixture or a handler-supported explicit initial-state plan. It must not assume that creating a new cursor/file reproduces the state at the selected node boundary. Prefer a test boundary that includes acquisition when reconstruction is otherwise ambiguous.

### 16.3 Normalization in assertions

Emit simple standalone transformations for supported built-in rules, such as comparing dictionaries with specified fields removed. Never use normalized placeholders as executable inputs unless valid for the application. Use the retained raw reconstructible inputs for invocation.

If a custom normalization rule is needed at test runtime, it must be expressible as independent user-owned Python helper code or an emitter-supported equivalent. Importing `pyrec.normalize` is forbidden in generated tests. Unsupported conversion produces a diagnostic.

### 16.4 Custom validators

Arbitrary Python validators operating on full framework run objects cannot generally be translated to standalone assertions. Supported paths are:

- A user supplies a standalone assertion helper accepting plain values.
- A registered assertion emitter produces equivalent code.
- The generator uses other selected assertions and explicitly reports the custom validator as omitted.

Required validators that cannot be emitted block a claim that the generated test reproduces all selected checks. No arbitrary validator decompilation is proposed.

### 16.5 Async emission

Proposed default for a self-contained async subject: emit a synchronous pytest function calling `asyncio.run()` around an async test body, with async dependencies mocked by `AsyncMock`. This requires no pytest async plugin.

For user fixtures needing an existing event loop, emit `pytest.mark.asyncio` only when a supported plugin and fixture contract are explicitly selected. Tests must await relevant child tasks before teardown; detached unfinished work is an unsupported generation case unless the user supplies a lifecycle fixture.

### 16.6 Example output

Illustrative application contract: `myapp.pricing.price_order` awaits `fetch_price` and returns a total. This is an example, not evidence from an actual project.

```python
import asyncio
from unittest.mock import AsyncMock, patch

from myapp.pricing import price_order


def test_price_order_uses_catalog_price():
    async def exercise():
        with patch(
            'myapp.pricing.fetch_price',
            new_callable=AsyncMock,
        ) as fetch_price:
            fetch_price.return_value = {'unit_price': 12}

            result = await price_order(sku='A1', quantity=2)

            assert result == {'sku': 'A1', 'total': 24}
            fetch_price.assert_awaited_once_with('A1')

    asyncio.run(exercise())
```

There is no framework import and no recording read. The assertion is on the real subject's result, not just the mocked dependency's configured return value.

### 16.7 Process-level generated tests

A standalone test may invoke a Python CLI through `runpy` in-process with explicit `sys.argv` and import-binding patches, or use a separate test bootstrap script that installs standard-library mocks before running the application. These approaches differ from simply launching a subprocess: parent-process monkeypatches do not propagate to a new interpreter.

Generation must select a supported strategy explicitly and report import-state/lifecycle limitations. If no standalone process bootstrap can be emitted faithfully, generate a callable-boundary integration test or report root generation as unsupported. Managed framework replay remains separate and is not embedded as the workaround.

## 17. Diagnostics and operational outputs

Use typed exceptions and structured error records:

| Code | Meaning |
|---|---|
| DISCOVERY_SOURCE_UNAVAILABLE | Source could not be inspected |
| HANDLER_INCOMPATIBLE | Installed integration version unsupported |
| PATCH_CONFLICT | Multiple owners or runtime rebinding conflict |
| PATCH_TARGET_UNAVAILABLE | Target missing or not writable |
| PATCH_OUTSIDE_PROJECT | Target would mutate a non-project binding, class, module, or original external object |
| RESOURCE_IDENTITY_AMBIGUOUS | No unambiguous binding from acquired resource to baseline resource |
| PROTOCOL_STEP_MISMATCH | Next resource step has a different operation or parameters |
| PROTOCOL_SEQUENCE_EXHAUSTED | Extra operation beyond the recorded sequence |
| PROTOCOL_SEQUENCE_INCOMPLETE | Required resource steps were not consumed |
| RESOURCE_CONCURRENT_ACCESS | Overlapping operations on one sequenced resource |
| RESOURCE_THREAD_VIOLATION | A sequenced resource used from a non-owning thread |
| CAPTURE_UNSUPPORTED_VALUE | No supported codec |
| RECORDING_INCOMPLETE | Root or invocations not finalized |
| REPLAY_LOOKUP_MISS | No matching identity |
| REPLAY_AMBIGUOUS_OUTCOME | Multiple candidate outcomes without selection policy |
| REPLAY_CODEC_INCOMPATIBLE | Recorded outcome cannot be restored |
| VALIDATION_FAILED | Expected versus actual behavior differs |
| VALIDATOR_ERROR | Validator itself failed unexpectedly |
| GENERATION_UNCONSTRUCTIBLE | Subject/input/receiver cannot be constructed |
| GENERATION_BINDING_AMBIGUOUS | Dependency patch lookup unresolved |
| GENERATION_NONSTANDALONE | Selected helper/codec requires framework runtime |

Errors include operation/node identifiers, invocation references, relevant normalized parameter summaries, handler/rule identities, and suggested user actions. Because redaction is out of scope, these diagnostics may contain sensitive data.

Proposed CLI status categories distinguish application failure, replay/validation failure, and framework configuration/internal failure. Exact numeric exit codes remain an API design decision. Do not hide an application nonzero exit merely because a recording was successfully written.

## 18. Failure semantics and evidence quality

### 18.1 Capture errors

Proposed default: capture errors make the run invalid for replay approval. If input encoding fails before a call, fail recording rather than execute an unrecordable call under an apparently complete session. A user-selected continue-with-errors mode may execute the real call, but marks an evidence gap and blocks automatic promotion.

If output encoding fails after an application call has already executed, report that the side effect may already have occurred. Do not retry the call automatically. If an application exception and an instrumentation/storage error happen together, preserve the application exception and record the framework failure separately where possible. Cleanup must not turn an application exception into a fabricated successful outcome.

### 18.2 Evidence quality flags

Maintain machine-readable flags including:

- Complete versus incomplete process capture.
- Embedded versus managed capture scope.
- Capture/codec failures.
- Known patch/discovery limitations encountered.
- Ordinary first-mode differing outcomes observed.
- Protocol sequence gaps, unconsumed steps, and invalid resource lifecycle.
- Project ownership violations or unsupported proxy requirements.
- Replay real-call fallback used.
- Inconclusive validator correspondence.
- Unreviewed versus approved expectations.

Absence of a known coverage warning does not prove all external I/O was intercepted. Flags describe known limitations, not a complete coverage certificate.

### 18.3 Fail-fast boundaries

Replay lookup misses fail at the intercepted call by default. Aggregate count or unused-call checks may fail only at completion. Setup incompatibilities fail before the application starts where possible. Generation failures are per candidate when independent candidates can still be emitted; the report must not imply all candidates succeeded.

## 19. Performance and scaling considerations

No numerical targets are specified. Benchmark before setting budgets.

### 19.1 Expected costs

- Initial discovery is proportional to configured project source size plus detector work. Installed dependency source size does not expand the scan.
- Warm discovery reuses source/detector caches but still verifies cache applicability.
- Capture cost scales with encoded payload size, not only call count.
- Ordinary replay lookup is expected O(1) for the hash index; protocol lookup is direct next-step access within one resource. Both include parameter encoding and comparison costs.
- Trajectory storage remains O(invocations) even when replay outcomes are deduplicated.
- Ordinary collect-all and mandatory protocol-step storage are proportional to retained payload volume. All protocol occurrences retain their outcome references.
- Normalization may double logical payload handling if both raw and normalized forms are materialized.

### 19.2 Proposed optimizations

- Cache safe signature binding metadata and ownership-checked project binding resolutions.
- Deduplicate immutable payload blobs by content digest.
- Avoid materializing the full tree until requested.
- Bound journal buffering and flush on root/session transitions.
- Defer installation of handlers for modules not yet imported.
- Keep payload-size limits configurable; exceeding a limit is an explicit unsupported capture, not truncation represented as a faithful result.

Do not optimize by skipping structural events needed for counts, parents, and validation. Do not introduce background threads into the initial core without separately specifying their patch and context behavior.

### 19.3 Measurements

Measure disabled-mode overhead, cold/warm startup, per-call capture latency, payload encoding cost, async throughput impact, peak memory, artifact growth, index-build time, and generated-test execution time. Use small calls and large payloads separately. Preserve benchmark methodology and environment information.

## 20. Sensitive-data and trust boundaries

The agreed scope permits recording PII and credentials and defers redaction, encryption, access controls, and retention design. Therefore:

- Raw artifacts, normalized artifacts, logs, generation reports, and generated code may all contain secrets.
- A normalized comparison view is not a privacy guarantee because raw replay data is retained.
- Publishing standalone tests may disclose copied production values.
- Custom handlers, codecs, normalization rules, factories, policies, and validators execute user-trusted Python code.
- Real-call fallback can send captured or current data to external services.

Documentation must state these facts clearly. No telemetry upload or hosted processing is required by this design; local operation is the proposed architecture. This is not a claim that local artifacts are secure.

## 21. Verification strategy

### 21.1 Unit-level framework tests

Test at least:

- Canonical encoding stability and type distinctions.
- Signature binding equivalence and failure handling.
- Normalization ordering, deterministic output, and raw-value preservation.
- Identity collision handling after normalization.
- Tagged value round trips for each supported codec.
- Exception reconstruction for supported classes.
- Ordinary first/count behavior and collect-all ambiguity.
- Resource-step reservation, exception consumption, sequence exhaustion, lifecycle transitions, and same-resource access guards.
- Ownership resolution for symlinks, editable packages, monorepos, vendor trees, and module aliases.
- Validator result classification and errors.
- Patch restoration for functions, methods, static/class methods, and instance overrides.
- AST emitter syntax, imports, and dependency reporting.

### 21.2 Runtime fixture applications

Maintain small fixture projects exercising:

1. A sync CLI calling a fake external adapter.
2. An async CLI with overlapping sibling tasks.
3. Repeated identical calls with the same outcome.
4. Repeated identical calls with different outcomes.
5. Recursive marked nodes.
6. Child tasks that outlive a marked parent.
7. A late import and a preexisting imported alias.
8. Project-owned instance targets and project-local proxies with different logical resources.
9. A capture serialization failure after a real side effect.
10. A known nondeterministic branch that may miss during replay.
11. Module import-time calls before post-import marking.
12. Detached pending tasks and forced worker termination.
13. A cursor with execute, multiple identical fetch calls returning distinct rows, end-of-data, and close.
14. File read/seek/read and queue receive/ack sequences with changing outcomes.
15. Two resources whose interleaving changes while their local step order stays fixed.
16. Same-resource overlapping awaits and cross-thread access that must fail.
17. Serial repeated acquisitions versus ambiguous concurrent acquisitions.
18. A project alias to an external module, asserting that the external module/class/original instance is never modified.

Fixtures must verify limitations as well as success paths. A missed import-time marked call must not be represented as observed.

### 21.3 Handler contract suite

Every handler runs a reusable contract suite:

- Original call executes exactly once in recording.
- Matched replay never invokes the original handler boundary.
- Supported result behavior is equivalent for the declared interface.
- Supported exceptions retain type and relevant data.
- Async interface remains awaitable.
- Unsupported versions/protocols fail explicitly.
- Installation and restoration are idempotent within the supported lifecycle.
- Only project-owned bindings are changed; external module/class/instance dictionaries and builtin identities remain unchanged.
- Stateful resources always retain each step and return distinct repeated-fetch outcomes correctly.
- Resource-reference results resolve to the correct existing proxy.
- Same-resource concurrency and cross-thread use fail explicitly.
- Nested boundary suppression does not remove unrelated application events.
- Capture does not consume streams or mutate parameters unexpectedly.

Tests against local fake services verify the handler’s project-visible boundary; pure mocked tests alone may miss incorrect interception placement.

Discovery tests use a synthetic project and separate dependency source tree, instrumenting discovery file enumeration/parsing to prove that no dependency source is scanned. Ordinary Python import machinery may load that dependency during application execution; those normal loads are not discovery scans and must not be misclassified. Test vendor folders, virtual environments, symlink escapes, and explicitly configured project-owned monorepo roots.

### 21.4 No-I/O replay tests

For controlled fixture projects, replace the original external endpoint with a sentinel that fails if called, or stop the local test service before replay. These tests establish isolation for the exercised handlers only, not universal process sandboxing.

### 21.5 Artifact and crash tests

Inject termination between payload creation, event append, manifest update, and finalization. Verify valid-prefix recovery, incomplete flags, missing-reference detection, and promotion rejection. Test malformed JSON, unsupported schema versions, and normalization/config mismatches.

### 21.6 Generated-test independence

For each supported generation fixture:

1. Generate tests.
2. Copy the application and declared test dependencies into a clean environment.
3. Exclude the framework package and all run artifacts.
4. Run pytest and verify expected success.
5. Introduce a controlled application regression and verify failure.
6. Check that no generated import references framework modules.
7. Check that tests do not load recording files or dispatch through a generated cassette engine.
8. For protocol fixtures, verify distinct fetch outcomes, cross-method order, exceptions consuming steps, extra-call rejection, and exhaustion assertions.
9. Assert that generated tests patch only project bindings and leave external modules/classes/original instances unchanged.

The controlled regression step is essential: a test that passes without detecting a meaningful behavior change may be asserting only its mocks.

### 21.7 Requirement acceptance mapping

| Requirement scenario | Design verification |
|---|---|
| A: Sync replay | Handler contract plus no-I/O fixture |
| B: Exception replay | Exception codec round trip and actual raised-type check |
| C: Automatic discovery | Project AST usage activates a local handler; dependency source is never scanned |
| D: Custom targets | Project import-path/instance targets and local proxies; reject external mutations |
| E: Order independence | Reverse distinct ordinary calls without changing lookup success |
| F: Duplicate calls | Ordinary first payload/count and separate invocation records; protocol steps never collapse |
| G: Missing match | Immediate typed lookup failure |
| H: Async integrity | Overlapping task tree and context cleanup tests |
| I: Normalization | Ignored field matches while raw result remains replayable |
| J: Approval | Successful run remains candidate by default |
| K: Custom validation | Plain function, marked outputs, assertion/error distinction |
| L: Standalone tests | Clean-environment pytest without framework/artifacts |
| M: Fixture assistance | Explicit user fixture reconstructs unsupported object |
| N: Unsupported generation | Diagnostic rather than misleading passing test |
| O: Cursor step replay | Exact per-resource execute/fetch/end-of-data/close sequence with distinct repeated fetch outcomes |
| P: Independent resources | Changed cross-resource interleaving preserves both local sequences |
| Q: Resource access violations | Overlapping async operations and non-owning thread rejected |
| R: Project-only boundary | No dependency source scan; no non-project mutation; explicit outside target rejected |

## 22. Requirement-to-component traceability

| Requirements | Primary components | Design sections |
|---|---|---|
| REC-01–04 | Session, runner, worker, root events | 4–5, 18 |
| DISC-01–06 | Project ownership policy, source inventory, detectors, activation planner | 6–7 |
| HAND-01–07 | Project-local handlers/proxies, codecs, protocol lifecycle and serial access guards | 7–8, 12 |
| DATA-01–04 | Snapshot capture, tagged values, exception codecs | 8, 10–11, 18 |
| NORM-01–06 | Rule engine, canonicalizer, raw/normalized views | 9 |
| REPLAY-01–07 | Replay index, matcher, duplicate policies | 12–13 |
| BASE-01–05 | Approval state and policy evaluator | 14 |
| VAL-01–06 | Validator inputs, built-ins, result reporting | 13 |
| TRACE-01–04 | Attribute registry, wrapper installation | 4, 7, 10 |
| TREE-01–07 | Contextvars, task registry, invocation events | 10 |
| Logical artifact model | Manifest, event journal, payloads, derived index | 11 |
| GEN-01–11 | Generation pipeline, IR, emitters | 15–16 |
| UNIT-01–05 | Reconstruction providers, boundary selection | 15–16 |
| Failure handling | Typed diagnostics and evidence flags | 17–18 |
| Sensitive data | Explicit raw-data handling limitations | 20 |
| Acceptance scenarios | Framework, handler, end-to-end tests | 21 |

## 23. Principal risks and mitigations

| Risk | Consequence | Design response |
|---|---|---|
| Static discovery misses dynamic use | Real I/O outside capture/replay | Best-effort contract, explicit registration, no sandbox claim |
| Existing aliases escape patching | Partial observation | Project-local alias wrappers, early startup, explicit adapter where needed |
| Alias traversal mutates external module | Violates project-only scope | Replace local alias with proxy; enforce patch-owner identity, not just target string |
| Proxy cannot preserve native object/type protocol | Incompatible application behavior | Declare limitation or choose higher project adapter; never patch vendor classes |
| Import-time marked execution | Calls happen before module wrapping | Explicit early registration or unsupported coverage |
| Normalization erases meaningful distinctions | Wrong match or weak assertions | Scoped rules, retained raw data, collision and provenance metadata |
| Repeated ordinary key yields varying results | Wrong response or invalid test | Ordinary ambiguity policy; stateful handlers must use resource sequences |
| Wrong resource binding or concurrent use | Incorrect protocol response | Explicit acquisition identity, per-resource counters, overlap/thread guards |
| Object protocol not captured | Replay returns incompatible object | Handler-specific reconstruction and declared supported interfaces |
| Ordinary first-mode deduplication loses later outputs | Incomplete ordinary-call analysis | Preserve structural events; protocol outcomes are never first-deduplicated |
| Async context mishandling | Incorrect tree parentage | Contextvars, task IDs, overlapping-task tests |
| Generator lacks object state | Invalid isolated tests | Fixtures/factories or explicit unsupported result |
| Mocks target wrong binding | Real dependency called | Captured/static binding resolution and clean-environment tests |
| Generated tests validate only mocks | False confidence | Subject-output assertions and controlled-regression verification |
| Raw production data copied into tests | Credential/PII disclosure | Explicit warnings; security features remain deferred |
| Custom helpers depend on framework | Generated tests not standalone | Separate emitter contracts and dependency audit |

## 24. Implementation dependency order

This is a technical dependency order, not release planning or a delivery schedule:

1. Define shared models, config validation, tagged encoding, and normalization.
2. Implement session lifecycle, sync/async invocation contexts, and artifact writing.
3. Implement ownership-checked project patch targets/proxies and fake ordinary/resource handlers to validate both contracts.
4. Implement ordinary replay, resource acquisition identities and step counters, serial-access guards, errors, and built-in validation.
5. Implement approval state and policy evaluator.
6. Implement project-only static discovery, project-module installation, and binding conflict handling.
7. Add real handlers selected separately by the project owner.
8. Implement marked-node reconstruction and standalone AST generation for simple callable boundaries.
9. Add user fixtures, supported custom emitters, async generation, and supported root tests.
10. Run end-to-end contract and independence suites before claiming broader support.

Do not start broad adapter implementation before validating replay semantics with repeated keys, object protocols, and async contexts.

## 25. Open decisions requiring explicit approval

| Decision | Proposed resolution | Still needed |
|---|---|---|
| Runtime/OS matrix | Python 3.11+ proposal | Maintainer-selected minimum and CI matrix |
| First integration set | No selection made | Concrete libraries, operations, versions |
| Raw plus normalized storage | Retain replayable raw values and normalized views | Confirm retention interpretation |
| Ordinary first-mode differing outcomes | Flag and require acknowledgement for promotion | Final default and approval UX |
| Resource acquisition identities | Explicit keys, owner-step identity, or declared serial acquisition ordinals | Handler-specific identity and lifecycle schemas; counter matching itself is required |
| Project root ownership | Explicit roots with resolved-path/exclusion checks; no external scanning/patching | Exact configuration and vendor/monorepo classification UX |
| Ordinary collect-all ambiguity | Error unless selector supplied; protocols use counters instead | Accepted ordinary selectors and interfaces |
| Capture errors | Fail recording by default; optional invalid partial run | Final operational preference |
| Replay fallback | Ordinary error default; explicit alternatives possible; virtual protocols fail without coherent state transfer | Which ordinary alternatives ship |
| Unused interactions | Fail approved-baseline validation | Confirm strict default |
| Internal seams | External-only automatic mocking initially | Whether/how users select internal mock targets |
| Entry-point launch forms | Script and module forms | Console scripts and other forms, if needed later |
| Storage scale | JSONL plus blobs and in-memory index | Payload/run limits and benchmark budgets |
| Function mark lifecycle | Startup/load scanning plus explicit registration | Whether dynamic closures need later support |
| Async generated tests | asyncio.run by default | Required fixture/plugin compatibility |
| Naming/license | Working name only | Final package name and open-source license |

## 26. Design summary

The core is a project-local patch-and-observation runtime with typed payloads and a context-local invocation tree. Discovery reads project source only. Wrappers/proxies modify project-owned bindings and never mutate installed libraries, standard-library implementations, or original external objects.

Ordinary replay uses normalized operation/parameter identities. Stateful protocols use a logical resource plus monotonic counter and verify operation/parameters at every step. Every protocol outcome is retained, so repeated fetch/read/receive calls can produce different recorded results. Same-resource access is serial; independent resources can interleave without global ordering.

Validation evaluates application observations and selected interaction expectations, with human approval as the default trust boundary. Standalone test generation is a separate compilation process from reconstructible observations to explicit pytest code, not an export of the replay engine.

The project can grow through handlers, codecs, normalization rules, validators, construction providers, and assertion emitters without claiming universal patch coverage, automatic correctness inference, or arbitrary object-state reconstruction.
