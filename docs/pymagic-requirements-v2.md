# Requirements: Python Recording, Replay, and Test Generation Framework

**Revision:** 2 — resource-sequenced protocols and project-only discovery/patching.

## 1. Purpose

Develop an open-source Python library that helps developers produce regression, integration, and isolated unit tests from observed executions of command-line applications.

The framework has two related capabilities:

1. **Record and replay application executions**
   - Discover known external integrations.
   - Patch supported boundaries to record interactions.
   - Replay application code against captured dependency responses.
   - Validate replay behavior using automatic and custom validators.

2. **Capture execution trajectories and generate tests**
   - Record invocations of explicitly marked application functions and methods.
   - Include intercepted external interactions in the same execution tree.
   - Use captured evidence and deterministic analysis to generate ordinary, editable, standalone pytest tests.

**Correctness principle:** Recorded behavior is evidence of what happened, not proof that it was correct. Human approval is the default mechanism for establishing a trusted baseline.

---

## 2. Requirement status

This document distinguishes:

- **Confirmed:** Explicitly selected in the discussion.
- **Derived:** Necessary to make the confirmed behavior technically coherent.
- **Proposed:** A recommended behavior or default that has not yet been explicitly selected.

Release sequencing, numerical performance targets, and supported integration versions are intentionally left undefined.

---

## 3. Scope

### 3.1 In scope

| Area | Requirements |
|---|---|
| Application types | Python command-line programs, synchronous and `asyncio` |
| Integration model | Developers integrate the library and explicitly enable recording or replay |
| Recording boundary | One complete process execution |
| Root inputs | Command-line arguments |
| Discovery | Static analysis of configured project-owned source only; recognize its usage of external libraries without scanning their source |
| Patch scope | Project-owned bindings, functions, methods, and project-local wrappers/proxies only; no mutation of code or objects owned by external packages |
| Automatic activation | Automatically enable available handlers for discovered integrations |
| External boundaries | Extensible adapters for HTTP, databases, filesystem operations, SDKs, caches, queues, RPC, and similar dependencies |
| Custom patch targets | Import-path functions/methods and methods on specific objects |
| Captured outcomes | Arguments, return values, and raised exceptions |
| Instrumentation | Function attributes with optional semantic information |
| Trajectory model | Nested invocation tree supporting overlapping async siblings |
| Matching | Ordinary calls: operation plus normalized parameters. Stateful protocols: logical resource plus monotonic step counter, with operation and normalized parameters verified at that step |
| Validation | Automatic validators and ordinary Python custom validators |
| Test output | Editable, standalone pytest source |
| Analysis | Deterministic rules and statistical analysis; no LLM dependency |

“Supported integration” means an integration for which an applicable handler exists. It does not imply universal coverage of every library in a category.

### 3.2 Out of scope

- Web application request capture and replay.
- Distributed tracing across services.
- Multiprocessing and multithreaded execution guarantees.
- Deterministic async scheduling.
- Controlling time, randomness, UUID generation, environment reads, or other nondeterministic execution sources.
- General reconstruction of mutations to input objects or arbitrary application state.
- General support for generators, streaming protocols, callbacks, and cancellation semantics unless a specific handler implements them. Explicit handler-supported cursor, file, and queue protocols use resource-sequenced replay.
- Concurrent or multithreaded operations on the same sequenced resource. Independent resources may be used concurrently.
- Source discovery in third-party libraries or patching any non-project binding, module, class, or instance.
- Trajectory grouping and clustering.
- Automated learning of correct versus incorrect behavioral patterns across groups.
- LLM-based analysis or generation.
- Recording migration and automatic adaptation to code changes.
- Redaction, encryption, retention policies, and recording access controls.
- Release planning and integration prioritization.

**Important boundary:** Statistical analysis is an acceptable technique, but group-based statistical inference cannot be an initial requirement while trajectory grouping remains out of scope.

---

## 4. Conceptual architecture

```mermaid
flowchart TD
    A[Developer configuration] --> B[Static discovery]
    B --> C[Handler registry and patch manager]

    C --> D[Recording execution]
    D --> E[Dependency interactions]
    D --> F[Marked function invocations]
    E --> G[Process execution artifact]
    F --> G

    G --> H[Review or promotion policy]
    H --> I[Approved baseline]

    I --> J[Replay execution]
    C --> J
    J --> K[Automatic and custom validators]
    K --> L[Validation results]

    G --> M[Test generation]
    I --> M
    M --> N[Standalone pytest source]
    O[User fixtures and factories] --> M
```

The replay system and generated tests have different runtime contracts:

- **Replay** uses framework-managed recorded data.
- **Generated tests** do not load framework recordings or require the framework at runtime.

Captured evidence may inform test generation, but emitted tests must materialize their own inputs, mocks, fixtures, and assertions.

---

## 5. Core terminology

| Term | Definition |
|---|---|
| Run | One instrumented process execution |
| Root invocation | The command-line execution represented at the top of a trajectory |
| Operation | A stable identifier for a patched function, method, or handler-defined external operation |
| Invocation | One execution of an operation or marked application callable |
| Sequenced resource | A handler-defined logical cursor, file, queue consumer, or similar resource with a serial protocol |
| Protocol step | One operation on a sequenced resource, identified by that resource’s next monotonic counter |
| Interaction | A captured call to an external boundary |
| Marked node | An application function or method carrying framework-recognized attributes |
| Trajectory | The nested invocation tree for a run |
| Normalization | Transformation of captured values for matching, comparison, and analysis |
| Baseline | A recording designated as expected behavior |
| Promotion | Approval of a candidate recording as a baseline |
| Validator | A function that evaluates captured or replayed behavior |
| Generated test | Standalone pytest source produced from available evidence and user-supplied construction rules |

**Derived requirement:** Invocation identity and replay lookup identity must be separate concepts.

- An **invocation ID** distinguishes events and supports tree structure.
- A **replay lookup key** identifies matching recorded dependency behavior.

Repeated calls may share a lookup key while remaining distinct invocation events.

---

# Part I — Recording and Replay

## 6. Developer integration and lifecycle

### REC-01: Explicit operating modes

The library must provide explicit configuration for:

- Disabled execution.
- Recording.
- Replay.

The precise Python API and configuration format remain design decisions.

### REC-02: Process-scoped recording

A recording session must represent one process execution and capture:

- Command-line arguments.
- Root execution start and completion.
- Observed marked invocations.
- Observed intercepted interactions.
- Normal completion versus an observed exception or abnormal termination.
- Whether recording completed successfully.

An abruptly terminated process may produce an incomplete recording. Such a recording must not be represented as complete.

### REC-03: Patch lifecycle

The patch manager must:

1. Resolve applicable handlers and custom patch targets.
2. Install patches before the execution being recorded or replayed.
3. Maintain per-run state.
4. Restore patched objects when the session ends, including on exceptions.

**Derived:** Framework and dependency code are outside the discovery and patch boundary. An internal-operation guard must additionally prevent framework work from re-entering a project-local wrapper or proxy and recursively recording its own operations.

### REC-04: Application inputs

CLI arguments are the only automatically supported root-input mechanism initially.

This does **not** imply capture or reconstruction of:

- Standard input.
- Working-directory contents.
- Environment configuration.
- Imported module state.
- Existing local files outside supported intercepted operations.

The user remains responsible for supplying execution prerequisites not covered by recording.

---

## 7. Static discovery and automatic handler activation

### DISC-01: Project-only scan scope

Discovery must inspect only configured project-owned Python source roots. It must not follow imports into installed dependencies, the standard library, or referenced external source trees.

Ownership is determined by resolved source paths and explicit project-root configuration, not by module-name prefixes or the fact that a file appears somewhere beneath a repository. Virtual environments, site-packages, vendor directories, and symlinks resolving outside approved roots are excluded. Project-owned packages in a monorepo or editable layout can be included through explicit roots.

### DISC-02: Detection mechanism

Within project source, discovery must identify external-library usage through:

- Imports and import aliases.
- Recognizable client or resource construction.
- Known functions, methods, and API entrypoints.
- Handler-provided static detection rules.

Discovery must not inspect the referenced library implementation to complete this analysis. A handler may use explicitly permitted version metadata for compatibility checks; this does not authorize scanning package source.

### DISC-03: Automatic activation

Detected integrations with applicable handlers must activate automatically at eligible project-owned bindings. A separate discovery report or approval workflow is not required.

A handler may replace a project import alias with a wrapper or a project-local proxy. It must not patch the referenced external module or class itself. Unavailable or unsafe project-local patch points produce actionable diagnostics rather than broader patching.

### DISC-04: Best-effort coverage

Static discovery must not claim complete coverage. Dynamic imports, runtime-generated code, escaped references, native behavior, and internal dependency calls may be missed.

Only supported interactions observable at project-owned boundaries are covered. Users can register additional eligible project targets or introduce a project-local adapter. Direct registration of an external target does not bypass the scope restriction.

### DISC-05: Project-only patch enforcement

The patch manager must enforce ownership for discovery-generated and user-registered targets. It must never mutate external modules, classes, or original third-party instances.

For example, replacing a project-owned imported function binding is allowed. Assigning to an attribute of the shared external module referenced by that binding is not. A project-local proxy can wrap an external object without modifying the original object.

Normal execution of dependency code through an unmodified original call in recording mode is allowed; patching or instrumenting that code is not.

### DISC-06: Handler conflicts

Multiple handlers targeting the same project binding must have explicit precedence or composition rules. The framework must not double-record the same boundary or fall back to patching library internals to resolve a conflict.

**Proposed:** Unresolved conflicts fail activation.

---

## 8. Integration handler contract

Each handler must define its interception level.

For example, an HTTP integration may wrap a client used through a project-owned binding, while a database integration may return a project-local connection/cursor proxy that intercepts execute and result retrieval. Interception level is handler-defined, but installation must remain inside the project-only patch boundary.

### HAND-01: Required responsibilities

A handler must provide enough functionality to:

| Responsibility | Description |
|---|---|
| Discovery | Identify applicable integration usage |
| Compatibility | Determine whether the installed integration can be supported |
| Installation | Locate an eligible project-owned binding and install a wrapper/proxy without modifying external code or objects |
| Replay mode | Declare ordinary identity matching or a resource-sequenced protocol |
| Resource lifecycle | For sequenced protocols, create/rebind logical resource identities, advance counters, and detect completion/closure |
| Operation identification | Produce the operation identifier |
| Input capture | Extract relevant call parameters |
| Outcome capture | Capture returned values or raised exceptions |
| Serialization | Encode supported values |
| Replay reconstruction | Produce an application-compatible response or exception |
| Cleanup | Restore original behavior |

### HAND-02: Application-compatible replay

Returning serialized dictionaries is not sufficient when the application expects a response object, cursor, file handle, or SDK object.

The handler must either:

- Reconstruct a compatible object or substitute implementing the supported interface; or
- Declare the operation unsupported.

### HAND-03: Sync and async support

A handler must explicitly identify whether it supports:

- Synchronous callables.
- Awaitable callables.
- Both.

Async wrappers must preserve the application’s expected awaitable interface.

### HAND-04: Unsupported behavior

Unsupported values or protocols must produce explicit diagnostics. The framework must not silently substitute `None`, a string representation, or another incompatible value and treat replay as valid.

### HAND-05: Custom patch targets

Users must be able to register:

- Functions and methods at project-owned import paths or bindings.
- Methods on specific project-owned object instances.
- Project-owned bindings that receive wrappers/proxies around external objects.

Original external objects must remain unmodified. A direct target such as an installed library’s module attribute is rejected even when explicitly requested; the user must identify a project-owned alias or adapter instead.

**Derived:** Instance-specific targets require registration in each process execution. Memory addresses cannot identify resources across runs.

### HAND-06: Stateful protocol capability

Handlers supporting cursors, file handles, queue consumers, or other multi-step resources must declare resource-sequenced matching. They must capture each supported step, including repeated identical calls with different outputs, end-of-data outcomes, and exceptions.

The framework must expose a logical resource identity and a monotonically increasing step counter. Each attempted supported operation consumes one step, including operations that raise exceptions. The counter is per resource, not global and not independently reset per method.

### HAND-07: Serial resource access

A sequenced resource must have at most one operation in flight. Overlapping async operations or multithreaded access to the same resource must be rejected or reported as unsupported, not silently reordered or serialized into a different program behavior. Independent resources may interleave freely.

---

## 9. Captured data and serialization

### DATA-01: Invocation payload

For supported calls, recording must capture:

- Operation or node identifier.
- Parameters.
- Return value, if successful.
- Exception description, if raised.
- Parent invocation.
- Invocation identity.
- Async task context where applicable.
- Timing information sufficient to represent overlapping invocations.
- For protocol calls: logical resource identity, protocol step counter, lifecycle transitions, and the outcome for that specific step.

### DATA-02: Exception fidelity

For supported exception types, replay must reproduce the exception type and relevant constructor data.

Original stack frames need not be recreated.

If an exception cannot be reconstructed faithfully, the framework must identify the limitation rather than claim equivalent replay.

### DATA-03: Serialization boundaries

The framework must define a supported value model and extension mechanism.

It must distinguish values whose types affect behavior, rather than treating all textual representations as interchangeable.

Examples requiring an explicit policy include:

- Bytes versus strings.
- Lists versus tuples.
- Non-string dictionary keys.
- Datetimes and decimals.
- Custom classes.
- Cyclic object graphs.

Exact built-in support remains an implementation decision.

### DATA-04: Serialization failure

A call that executes successfully but cannot be recorded must not be represented as a successfully replayable interaction.

The run must retain enough error information to explain the recording gap.

---

## 10. Normalization

### NORM-01: Scope

Normalization must be applicable to all captured application payloads, including:

- CLI arguments.
- Marked-node parameters and outputs.
- Dependency parameters and outputs.
- Exception payloads.
- Data supplied to validators.

Framework bookkeeping identifiers are structural metadata, not values to indiscriminately strip.

### NORM-02: Configuration

Normalization must support framework/handler rules and user-defined rules.

Examples:

- Removing an irrelevant timestamp field.
- Replacing a generated identifier with a placeholder.
- Normalizing temporary paths.
- Ignoring designated fields in comparisons.

The framework must not assume every timestamp, UUID, or variable-looking string is semantically irrelevant.

### NORM-03: Determinism

Given the same value and normalization configuration, normalization must produce the same comparison representation.

### NORM-04: Explicit limitation

Normalization does not make program execution deterministic.

If a random choice or current time changes application control flow, replay may encounter different calls and fail. That is expected within the agreed scope.

### NORM-05: Information loss

**Derived:** The design must distinguish:

1. An application-compatible replay payload.
2. A normalized representation used for identity, comparison, and analysis.

Destructive normalization can make replay impossible. For example, deleting a token from a recorded response may prevent later application code from using it.

The storage representation is not yet selected, but the framework must not silently erase data required to fulfill its replay contract. If only a normalized substitute is retained, that substitute must be usable by the supported application interaction.

### NORM-06: Identity collisions

Normalization may cause originally different calls to share a replay key.

For ordinary calls these cases follow the documented duplicate-call policy. For sequenced protocols, the resource and step distinguish occurrences, but normalized operation parameters must still match the expected step. Normalization must not delete or rewrite structural resource identities or counters.

---

## 11. Replay matching

### REPLAY-01: Two matching modes

**Ordinary calls:** match using **operation identifier + normalized parameters**. Global execution order and parent/task identity are not lookup components.

**Stateful protocol calls:** match using **logical resource identity + monotonic step counter**, then verify that the operation and normalized parameters equal the recorded expectation at that step. An equivalent composite identity is resource + step + operation + normalized parameters, provided a wrong operation at the next step fails rather than searching ahead.

Protocol order is intentionally significant within one resource. There is no global order across independent resources or ordinary calls.

### REPLAY-02: Ordinary duplicate policies

For ordinary, non-protocol calls the accepted approaches are:

| Policy | Behavior |
|---|---|
| First outcome plus occurrence count | Retain the first outcome and total number of calls; the count is for validation, not outcome selection |
| Collect all | Retain all outcomes; correspondence is not guaranteed without an explicit selection policy |

**Proposed ordinary-call default:** First outcome plus occurrence count.

Neither policy may replace required step-by-step capture for a handler-declared sequenced protocol.

### REPLAY-03: Stateful protocol sequencing

A cursor example must preserve distinct outcomes for identical calls:

~~~python
cursor.execute('SELECT id FROM orders')  # step 0
cursor.fetchone()                        # step 1 -> (101,)
cursor.fetchone()                        # step 2 -> (102,)
cursor.fetchone()                        # step 3 -> None
cursor.close()                           # step 4
~~~

Replay must advance the cursor’s counter and return each step’s own recorded outcome. It must not reuse the first fetched row for subsequent fetches. Supported exceptions also consume their recorded step.

The handler must bind a replay resource to the correct recorded logical resource. Identical acquisitions require an explicit user resource key or a documented serial acquisition ordinal within an unambiguous owner. Ambiguous concurrent acquisitions must not be matched by process-wide arrival order.

A mismatch, extra step, wrong resource, or operation after recorded closure fails immediately by default. Unconsumed steps are detected on closure or final validation. Re-executing a query does not reset the resource counter; obtaining a new resource starts a new sequence. Supported seek, reset, or acknowledgement operations are ordinary steps in that resource’s protocol.

For stateful behavior not declared as a sequenced protocol, such as repeated polling under ordinary matching, first-outcome fidelity remains limited. Users must select an appropriate handler/matching mode or explicit response policy.



### REPLAY-04: Missing match

An unmatched interaction must fail immediately by default.

The failure must include:

- Operation identifier.
- Relevant normalized parameters.
- Invocation context.
- A reason no usable match was found.

### REPLAY-05: Configurable mismatch behavior

Users must be able to select alternatives to fail-fast behavior.

The exact supported alternatives remain unspecified. Real-call fallback for ordinary calls, if implemented, must be explicit because it can cause external side effects. For virtual stateful resources, generic fallback is unsupported unless a handler can establish coherent real-service state; the default is immediate protocol failure.

### REPLAY-06: External-call suppression

Matched, intercepted calls must use recorded behavior instead of invoking the real dependency.

This is **not a global sandbox guarantee**: unsupported or undiscovered operations may still perform real I/O.

### REPLAY-07: Unused expected interactions

Missing expected calls and unconsumed resource protocol steps must be detectable by required-call and call-count validators.

Whether unused baseline interactions always fail replay, or only fail when those validators are enabled, must be an explicit configuration decision.

---

## 12. Baseline approval and promotion

### BASE-01: Default review

New recordings must not become trusted baselines automatically by default.

The user must be able to approve or reject a candidate.

### BASE-02: Automatic promotion

The framework must support configurable automatic-promotion policies.

### BASE-03: Policy inputs

A policy must be able to inspect relevant run information, such as:

- Recording completeness.
- Observed root outcome.
- Capture and serialization errors.
- Validator results, when available.
- User-defined conditions.

### BASE-04: Proposed default policy

Recommended defaults:

- Automatic promotion disabled.
- Incomplete recordings ineligible.
- Recordings with capture failures ineligible.
- Successful process completion alone does not establish correctness.

If users enable automatic promotion, they must select or define the conditions under which observed behavior becomes trusted.

### BASE-05: Approval metadata

The artifact must distinguish:

- Unreviewed recording.
- Human-approved baseline.
- Automatically promoted baseline.

Approval is a trust decision, not proof of correctness.

---

## 13. Validation

### VAL-01: Automatic validator families

The framework must support the six selected categories:

| Category | Typical checks |
|---|---|
| Return values | Normalized equality or configured field comparisons |
| Exceptions | Expected type and supported exception data |
| Dependency requests | Expected normalized request parameters |
| Required/forbidden calls | Expected operations occur; prohibited operations do not |
| Counts and ordering | Expected multiplicity and explicitly applicable ordering |
| Schema and types | Output shape and type compatibility |

### VAL-02: Observed versus general behavior

A validator inferred from one execution must not be presented as a universally valid invariant.

For example:

- Observing a list of length three supports a baseline comparison.
- It does not establish that every valid execution must return three items.

### VAL-03: Ordering constraints

Ordinary-call lookup must remain order-independent. Stateful protocol lookup must enforce per-resource step order; this is required matching semantics, not merely an optional ordering validator.

Ordering validators are separate and may enforce meaningful constraints where configured.

For async siblings, the framework must not infer a required total order from one observed interleaving.

### VAL-04: Custom validators

Custom validators must be ordinary Python functions operating on:

- Automatically collected execution data.
- Marked-node outputs.
- Applicable baseline and replay observations.

They must not require users to implement framework-specific classes merely to write a validator.

### VAL-05: Validator failures

A validator assertion failure must be distinguishable from a validator implementation error.

**Proposed result categories:**

- Pass.
- Fail.
- Inconclusive.
- Validator error.

### VAL-06: Explainability

Failed validation must identify:

- Validator.
- Relevant invocation or operation.
- Expected and actual values where applicable.
- Applied normalization where it affects interpretation.

---

# Part II — Execution Trajectories

## 14. Marked application nodes

### TRACE-01: Attribute-based marking

Functions and methods must be marked using framework-recognized function attributes.

A convenience helper may set those attributes, but the marking contract itself is attribute-based.

### TRACE-02: Optional semantics

Marks may carry semantic information.

**Proposed fields include:**

- Explicit node identifier.
- Human-readable label.
- Operation category.
- Test-generation eligibility.
- Fixture or factory reference.
- Associated validators.

The exact attribute names and metadata schema remain design decisions.

### TRACE-03: Instrumentation behavior

For marked synchronous and asynchronous callables, instrumentation must capture:

- Entry.
- Parameters.
- Normal return or raised exception.
- Parent context.
- Task context and timing.

### TRACE-04: No unnecessary full tracing

Unmarked application functions need not become trajectory nodes.

Their execution remains visible indirectly through descendant marked nodes and external interactions.

---

## 15. Tree structure and async behavior

### TREE-01: Single parent

Every captured invocation except the process root must have one parent.

### TREE-02: External interactions

An external interaction must attach to the nearest active instrumented parent, or to the process root when no marked parent is active.

### TREE-03: Async context isolation

Concurrent tasks must maintain separate current-invocation contexts so that events are not attached to whichever task happened to run most recently.

### TREE-04: Overlapping siblings

Sibling invocations may overlap. The data model must not equate sibling storage order with required execution order.

### TREE-05: Task creation context

The framework must preserve enough context to associate async work with the invocation from which it was launched.

A child task may outlive the parent’s active call duration; the representation must tolerate that.

### TREE-06: Scope limit

Cross-task causal graphs, explicit join edges, and deterministic scheduling are not required.

### TREE-07: Deduplication boundary

Deduplicating ordinary external replay payloads must not erase trajectory occurrences. Stateful protocols must retain an outcome reference for every step, even when multiple steps share identical parameters.

A tree may contain several invocation records referencing one shared outcome entry. This preserves structure and counts while avoiding duplicated payload storage.

---

## 16. Logical artifact model

The storage format is not yet selected. The logical model must represent at least:

| Entity | Required information |
|---|---|
| Run | Run identity, CLI arguments, completion state, root outcome, applicable configuration |
| Invocation | Invocation ID, parent ID, node kind, operation/node identity, task context, timing |
| Input | Captured parameters and normalized representation |
| Outcome | Return value or exception representation |
| Replay entry | Matching mode; ordinary lookup key/outcomes/count, or logical resource plus step-indexed operation, normalized parameters, and exact outcome references |
| Resource | Logical identity, acquisition/owner identity, protocol type, per-resource step count, closure/completeness state |
| Approval | Review/promotion status and decision basis |
| Validation result | Validator identity, status, affected observations, explanation |

Physical storage may combine these entities, but their responsibilities must remain distinguishable.

---

# Part III — Standalone Test Generation

## 17. Generation contract

### GEN-01: Standalone output

Generated tests must:

- Be ordinary Python pytest files.
- Be editable.
- Run without installing this framework.
- Run without loading framework recording artifacts.

Tests may depend on the application and explicitly required test dependencies.

### GEN-02: Embedded test data

Generated tests must express required inputs, expected outputs, and mock behavior through ordinary Python code and fixtures.

They must not hide a replay engine or recording loader inside the generated output and call that a standalone unit test.

### GEN-03: Supported test categories

| Category | Expected boundary |
|---|---|
| Regression/characterization | Exercise approved observed behavior and assert its selected outcomes |
| Integration-style | Exercise multiple real application components with external boundaries mocked |
| Isolated unit | Invoke a selected function/method with required surrounding dependencies replaced |

These categories may overlap. “Regression” describes purpose; “unit” and “integration” describe isolation and execution scope.

### GEN-04: Review status

Tests derived from unapproved observations must be identifiable as unreviewed candidates.

Tests derived from an approved baseline inherit that approval context, but still require review of the generated code where appropriate.

---

## 18. Input and state reconstruction

### UNIT-01: Supported automatic cases

Automatic isolated-unit generation must be available when:

- The callable can be located.
- Inputs can be represented as Python test data.
- Required receiver or object state can be constructed.
- Necessary dependencies can be mocked faithfully.
- Expected behavior can be asserted.

### UNIT-02: User-assisted cases

Users must be able to supply:

- Object factories.
- Pytest fixtures.
- Input constructors.
- Expected-value constructors.
- Dependency setup.

### UNIT-03: Unsupported cases

When the framework cannot reconstruct a usable test boundary, it must explain why.

It must not generate a superficially passing test that omits essential setup or mocks the subject under test.

### UNIT-04: Initial-state limitation

Capturing call parameters and outcomes alone does not capture all method receiver state or module globals.

Generation must therefore restrict itself to supported reconstructible cases or require user assistance.

### UNIT-05: Internal mocks

Whether the generator may automatically mock internal application methods remains unresolved.

External integrations can be mocked under the confirmed scope. Internal-mocking policy must be selected before promising broad isolated-unit generation.

---

## 19. Assertions and mocks

### GEN-05: External mocks

Generated mocks must be based on the selected test’s dependencies, not indiscriminately every interaction in the whole process. They must patch only project-owned lookup bindings and must not mutate installed libraries or original third-party objects.

For supported stateful protocols, generated tests must emit ordinary per-test mocks/fakes with per-resource step counters and explicit expected operation/argument/outcome sequences. These are standalone test fixtures, not framework recording loaders. Each step must validate both operation and parameters; separate per-method side-effect lists are insufficient when cross-method order matters. Unsupported resource reconstruction must produce a diagnostic.

### GEN-06: Async support

For async functions and dependency methods, generated tests must use compatible async invocation and mocking mechanisms.

They must declare any required async pytest plugin, or use an appropriate self-contained event-loop invocation pattern.

### GEN-07: Assertions

Generated assertions must support the selected automatic validator families where their logic can be emitted as standalone code.

### GEN-08: Custom validators

A custom validator must not silently introduce a runtime dependency on the framework.

If it requires a user-owned helper module, that dependency must be explicit. If it requires framework-specific runtime objects, standalone conversion is unsupported unless an independent equivalent is provided.

### GEN-09: Normalized expectations

A normalized placeholder must not automatically become an executable application input.

For example, `"<generated-id>"` may be suitable for comparison but unsuitable as an actual UUID argument.

The generator must use reconstructible inputs and emit normalization-aware assertions only where it can do so independently.

### GEN-10: No invented oracle

Initially generated tests must use observed or explicitly user-provided expected behavior.

Generating new scenarios and inferring their correct outcomes is not established by the current scope.

### GEN-11: Generation diagnostics

Each generation attempt must produce either:

- A generated test; or
- A specific explanation of missing inputs, unsupported values, ambiguous outcomes, or unresolved setup.

No grouping or clustering capability is required to generate tests for individually selected runs or nodes.

---

## 20. Failure handling

The framework must distinguish at least:

| Failure | Expected treatment |
|---|---|
| Handler installation failure | Actionable setup error |
| Unsupported serialization | Recording/generation limitation, not successful capture |
| Unmatched replay call | Immediate failure by default |
| Ambiguous ordinary duplicate outcomes | Documented ordinary duplicate policy; no fidelity claim |
| Protocol mismatch/extra or missing step | Resource-specific sequence failure |
| Concurrent or cross-thread resource access | Explicit unsupported-access failure |
| Non-project patch target | Reject; require project-owned binding/proxy |
| Baseline behavior mismatch | Validation failure |
| Validator implementation error | Separate validator error |
| Incomplete recording | Explicit incomplete state |
| Unsupported unit boundary | Generation diagnostic |
| Real-call fallback | Explicitly configured behavior, never silently implied |

Application exceptions intentionally captured for replay must remain distinguishable from framework failures.

---

## 21. Sensitive data and maintenance boundaries

As requested:

- Recordings may include PII and credentials.
- No redaction, encryption, retention, or access-control implementation is required in this scope.
- Re-recording and adaptation after code changes are the user’s responsibility.

Consequences must be documented:

1. Raw recordings are sensitive artifacts.
2. Generated tests may also contain sensitive data copied from captured inputs or outputs.
3. Neither recordings nor generated tests should be assumed safe to publish or commit.
4. Removing credential fields through normalization may break faithful replay or input reconstruction.

This is a documented limitation, not an implied security guarantee.

---

## 22. Acceptance scenarios

These define observable success without assigning release priorities.

### A. Synchronous dependency replay

**Given** a CLI program calls a supported external operation,
**when** it is recorded and subsequently replayed,
**then** the intercepted operation returns the captured supported outcome without calling the real dependency.

### B. Exception replay

**Given** a supported operation raises a reconstructible exception,
**when** replay reaches the matching call,
**then** an exception of the supported expected type and data is raised.

### C. Automatic discovery

**Given** recognizable integration usage in configured project-owned source,
**when** the framework initializes,
**then** the available handler is enabled at an eligible project-owned binding without scanning or patching the referenced external library.

### D. Custom target

**Given** a user registers a project-owned import-path function, binding, or eligible instance method,
**when** that target executes during recording,
**then** its supported parameters and outcome are captured and can be replayed.

### E. Order-independent ordinary matching

**Given** two distinct ordinary matching keys were recorded,
**when** replay invokes them in the opposite order,
**then** matching succeeds unless an explicitly enabled ordering validator rejects the behavior.

### F. Repeated identical calls

**Given** repeated ordinary calls share a lookup key under first-outcome-plus-occurrence-count mode,
**then** one outcome is retained, multiplicity is recorded, and separate trajectory occurrences remain representable.

### G. Missing match

**Given** replay encounters a key absent from the recording,
**then** it fails immediately by default and identifies the operation and normalized inputs.

### H. Async trajectory integrity

**Given** concurrent tasks invoke marked nodes and external dependencies,
**then** each event is associated with the correct parent context, and independent sibling ordering is not required; operations on one sequenced resource still obey its serial protocol.

### I. Normalized comparison

**Given** a configured normalization rule ignores a changing field,
**then** matching and applicable validation use the normalized representation.

This scenario does not require replaying the same nondeterministic control-flow branch.

### J. Human approval default

**Given** a successful new recording with no automatic-promotion policy enabled,
**then** it remains unapproved until the user approves it.

### K. Custom validation

**Given** a user-defined Python validator,
**then** it can inspect collected execution data and marked-node outputs, and its assertion failures are distinguishable from implementation errors.

### L. Standalone generated test

**Given** a reconstructible selected function and captured expected behavior,
**when** a pytest test is generated,
**then** it runs in an environment containing the application and declared test dependencies, but not this framework or its recording artifacts.

### M. User-assisted unit generation

**Given** an object cannot be reconstructed automatically but a suitable user fixture is provided,
**then** generation uses that fixture explicitly.

### N. Unsupported unit generation

**Given** essential state cannot be reconstructed and no fixture exists,
**then** generation reports the limitation rather than emitting a misleading passing test.

---

### O. Cursor step replay

**Given** one cursor records execute, two identical fetch calls returning different rows, end-of-data, and close,
**when** replay runs those operations serially,
**then** each call receives its own step’s outcome; extra, skipped, or reordered operations fail.

### P. Independent resources

**Given** two recorded cursors or other resources with explicit identities,
**when** replay interleaves the resources differently while preserving each resource’s own sequence,
**then** both replay successfully without a global order constraint.

### Q. Resource access violations

**Given** one sequenced resource already has an operation in flight,
**when** another task or thread attempts an overlapping operation,
**then** the framework reports unsupported concurrent resource access rather than silently matching by arrival order.

### R. Project-only boundary

**Given** project code imports a library installed outside its configured roots,
**when** discovery and recording/replay run,
**then** only project sources are scanned and only project-owned bindings are modified; the library’s module/class/instance attributes remain unchanged. An explicit external patch target is rejected.

---

## 23. Remaining design decisions

These do not prevent defining the project, but they must be resolved during technical design.

| Decision | Why it matters |
|---|---|
| Python versions and operating systems | Determines patching, typing, and async compatibility |
| Initial handlers and supported versions | “Most integrations” is not a measurable implementation target |
| Attribute names and metadata schema | Defines the public instrumentation contract |
| Configuration and session APIs | Defines developer integration |
| Serialization format and supported types | Determines recording and replay fidelity |
| Replay payload versus normalized representation | Prevents normalization from destroying required data |
| Ordinary duplicate policy default and collect-all selection | Determines behavior for repeated ordinary calls; declared protocols always use step matching |
| Protocol handlers and resource acquisition keys | Specifies supported cursor/file/queue operations and unambiguous resource rebinding |
| Project source roots and exclusions | Defines enforceable ownership, including monorepo, editable, and vendor layouts |
| Alternative mismatch policies | Determines side effects and replay strictness |
| Unused-interaction default | Determines required-call enforcement |
| Internal method mocking | Determines isolated-unit generation reach |
| Test/helper file organization | Determines portability of generated fixtures and validators |
| Promotion policy syntax | Defines configurable approval |
| Performance and volume targets | Required before making overhead or scalability guarantees |

## 24. Central architectural conclusions

1. **Keep replay matching separate from trajectory identity.** Deduplicated interactions still need distinct invocation events in the execution tree.

2. **Use counters for stateful protocols, not for global execution ordering.** Each resource has a serial step sequence; ordinary calls remain order-independent and independent resources may interleave.

3. **Keep normalization separate from execution control.** The framework compares normalized observations; it does not guarantee deterministic execution.

4. **Keep replay artifacts separate from generated test runtime.** Generated tests must contain explicit setup, mocks, and assertions without a framework recording loader.

5. **Treat isolated-unit generation as conditional.** It works automatically for reconstructible boundaries and otherwise requires user factories or fixtures.

6. **Do not infer correctness from frequency or successful completion.** Approval policies establish trusted baselines; observations alone do not.

7. **Keep discovery and patching project-local.** Analyze project usage of libraries and wrap project bindings or returned-resource proxies. Never scan referenced library source or patch external implementations.

8. **Do not promise comprehensive external-I/O isolation from static discovery.** Supported project-boundary calls can be replayed; hidden dependency-internal operations remain outside interception.
