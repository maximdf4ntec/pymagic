"""A single-use session shared by ordinary replay and execution trajectories."""
import asyncio
import inspect
import threading
import time
import weakref
from pathlib import Path

from pyrec.models.artifacts import FORMAT, read_artifact, trajectory_tree, write_artifact
from pyrec.models.context import ACTIVE, PARENT, SUPPRESS
from pyrec.models.errors import CaptureError, ConfigurationError, PyrecError, ReplayError, ValidationError
from pyrec.core.normalization import ParameterRules
from pyrec.core.ownership import Project
from pyrec.models.values import canonical, capture_exception, decode, encode, result_outcome, restore_outcome


class Span:
    def __init__(self, session, name, kind, parameters, metadata=None):
        self.event = {
            "id": str(len(session.events)), "parent": PARENT.get(),
            "name": name, "kind": kind, "parameters": encode(parameters),
            "metadata": encode(metadata or {}), "task": session.task_id(),
            "start_ns": time.monotonic_ns(), "end_ns": None, "outcome": None,
        }
        session.events.append(self.event)
        self.token = PARENT.set(self.event["id"])

    def finish(self, outcome):
        self.event["outcome"] = outcome
        self.event["end_ns"] = time.monotonic_ns()

    def close(self):
        PARENT.reset(self.token)


class Session:
    def __init__(self, mode="record", *, output=None, baseline=None,
                 project_roots=None, ignore=None, launch=None, strict=True):
        if mode not in ("record", "replay", "trace"):
            raise ConfigurationError("mode must be record, replay, or trace")
        if (mode == "replay") != (baseline is not None):
            raise ConfigurationError("only replay requires a baseline")
        self.mode = mode
        self.output = Path(output).resolve() if output is not None else None
        self.project = Project(project_roots or [Path.cwd()])
        self.baseline = read_artifact(baseline, baseline=True) if baseline else None
        previous = self.baseline["rules"] if self.baseline else None
        self.rules = ParameterRules(previous if ignore is None else ignore)
        if previous is not None and self.rules.config() != previous:
            raise ConfigurationError("normalization differs from baseline")
        if self.output is not None and baseline is not None and self.output == Path(baseline).resolve():
            raise ConfigurationError("replay cannot overwrite its baseline")
        self.launch = dict(launch or {})
        self.strict = strict
        self.events = []
        self.calls = {}
        self.resources = {}
        self.resource_proxies = {}
        self.counts = {}
        self.faults = []
        self.root = None
        self.artifact = None
        self._tasks = weakref.WeakKeyDictionary()
        self._used = False
        self._active = False
        self._binding_owners = {}
        self._acquisitions = {}

    def __enter__(self):
        if self._used or ACTIVE.get() is not None:
            raise ConfigurationError("nested or reused sessions are unsupported")
        self._used = True
        self._active = True
        self._thread = threading.get_ident()
        self._token = ACTIVE.set(self)
        self._parent_token = PARENT.set(None)
        try:
            self._root_span = Span(self, "process", "root", self.launch)
        except BaseException:
            self._active = False
            PARENT.reset(self._parent_token)
            ACTIVE.reset(self._token)
            raise
        return self

    def __exit__(self, exc_type, exc, traceback):
        deferred = None
        try:
            self.root = self._root_outcome(exc)
            if isinstance(exc, PyrecError):
                self.faults.append(str(exc))
            self._root_span.finish(self.root)
            if self.mode == "replay" and not self.faults:
                try:
                    self._validate_replay()
                except PyrecError as error:
                    self.faults.append(str(error))
                    deferred = error
            for event in self.events:
                if event["outcome"] is None:
                    self.faults.append("pending invocation: " + event["name"])
            if self.faults and (exc is None or isinstance(exc, SystemExit)) and deferred is None:
                deferred = ValidationError("session incomplete: " + "; ".join(self.faults))
            self.artifact = self._make_artifact()
            if self.output is not None:
                write_artifact(self.output, self.artifact)
        finally:
            self._active = False
            self._root_span.close()
            PARENT.reset(self._parent_token)
            ACTIVE.reset(self._token)
        if deferred is not None:
            raise deferred from exc
        return False

    def _root_outcome(self, exc):
        if exc is None:
            return {"kind": "exit", "code": 0}
        if isinstance(exc, SystemExit):
            code = exc.code if type(exc.code) is int else (0 if exc.code is None else 1)
            return {"kind": "exit", "code": code}
        if isinstance(exc, PyrecError):
            return {"kind": "framework_error", "type": type(exc).__name__, "message": str(exc)}
        try:
            return capture_exception(exc)
        except CaptureError:
            self.faults.append("unsupported root exception: " + type(exc).__name__)
            return {"kind": "aborted", "type": type(exc).__name__}

    def _make_artifact(self):
        return {
            "format": FORMAT, "mode": self.mode, "complete": not self.faults,
            "launch": self.launch, "rules": self.rules.config(), "root": self.root,
            "calls": self.calls, "resources": self.resources, "events": self.events,
            "trajectory": trajectory_tree(self.events), "faults": self.faults,
            "limitations": ["explicit instrumentation", "no global I/O sandbox",
                            "no time/randomness control", "no baseline approval workflow"],
        }

    def _validate_replay(self):
        if canonical(self.root) != canonical(self.baseline["root"]):
            raise ValidationError("root outcome differs")
        expected = {key: entry["count"] for key, entry in self.baseline["calls"].items()}
        if self.strict and expected != self.counts:
            raise ValidationError("ordinary call counts differ")
        resources = self.baseline["resources"]
        if set(resources) != set(self.resource_proxies):
            raise ValidationError("acquired resource set differs")
        for key, proxy in self.resource_proxies.items():
            if proxy._busy or proxy._index != len(resources[key]["steps"]):
                raise ValidationError("unconsumed resource steps: " + key)

    def ensure_active(self):
        if not self._active or ACTIVE.get() is not self:
            raise ConfigurationError("session used outside its scope")
        if threading.get_ident() != self._thread:
            raise ConfigurationError("session cannot be used across threads")

    def task_id(self):
        try:
            task = asyncio.current_task()
        except RuntimeError:
            task = None
        if task is None:
            return None
        if task not in self._tasks:
            self._tasks[task] = "task-" + str(len(self._tasks) + 1)
        return self._tasks[task]

    def fail(self, error):
        self.faults.append(str(error))
        raise error

    def span(self, name, kind, parameters, metadata=None):
        self.ensure_active()
        return Span(self, name, kind, parameters, metadata)

    def _prepare(self, function, operation, args, kwargs, external, metadata):
        self.ensure_active()
        owner = self._binding_owners.get(function)
        if owner is None:
            self.project.require_callable(function)
        else:
            self.project.require(owner)
        bound = inspect.signature(function).bind(*args, **kwargs)
        bound.apply_defaults()
        try:
            parameters = decode(encode(dict(bound.arguments)))
            span = self.span(operation, "external" if external else "node", parameters, metadata)
            return parameters, span
        except PyrecError as failure:
            self.fail(failure)

    def _lookup(self, operation, parameters):
        key, identity = self.rules.identity(operation, parameters)
        entry = self.baseline["calls"].get(key)
        if entry is None or canonical(entry["identity"]) != canonical(identity):
            self.fail(ReplayError("no recorded match for " + operation))
        self.counts[key] = self.counts.get(key, 0) + 1
        self.calls[key] = {**entry, "count": self.counts[key]}
        return entry["outcome"]

    def _store(self, operation, parameters, outcome):
        key, identity = self.rules.identity(operation, parameters)
        if key not in self.calls:
            self.calls[key] = {"identity": identity, "count": 1, "outcome": outcome, "divergent": False}
        else:
            item = self.calls[key]
            if canonical(item["identity"]) != canonical(identity):
                self.fail(CaptureError("identity digest collision"))
            item["count"] += 1
            item["divergent"] |= canonical(item["outcome"]) != canonical(outcome)

    def application_failure(self, span, exc):
        if isinstance(exc, PyrecError):
            self.faults.append(str(exc))
            span.finish({"kind": "framework_error", "message": str(exc)})
            return None
        try:
            outcome = capture_exception(exc)
        except CaptureError as failure:
            self.faults.append(str(failure))
            span.finish({"kind": "unsupported_exception", "type": type(exc).__name__})
            return None
        span.finish(outcome)
        return outcome

    def invoke(self, function, operation, args, kwargs, *, external, metadata=None):
        if SUPPRESS.get() and external:
            return function(*args, **kwargs)
        parameters, span = self._prepare(function, operation, args, kwargs, external, metadata)
        token = None
        try:
            if external and self.mode == "replay":
                outcome = self._lookup(operation, parameters)
                span.finish(outcome)
                return restore_outcome(outcome)
            if external:
                token = SUPPRESS.set(True)
            try:
                value = function(*args, **kwargs)
            except BaseException as exc:
                outcome = self.application_failure(span, exc)
                if external and outcome is not None:
                    self._store(operation, parameters, outcome)
                raise
            outcome = result_outcome(value)
            span.finish(outcome)
            if external:
                self._store(operation, parameters, outcome)
            return value
        except PyrecError as failure:
            self.faults.append(str(failure))
            if span.event["outcome"] is None:
                span.finish({"kind": "framework_error", "message": str(failure)})
            raise
        finally:
            if token is not None:
                SUPPRESS.reset(token)
            span.close()

    async def invoke_async(self, function, operation, args, kwargs, *, external, metadata=None):
        if SUPPRESS.get() and external:
            return await function(*args, **kwargs)
        parameters, span = self._prepare(function, operation, args, kwargs, external, metadata)
        token = None
        try:
            if external and self.mode == "replay":
                outcome = self._lookup(operation, parameters)
                span.finish(outcome)
                return restore_outcome(outcome)
            if external:
                token = SUPPRESS.set(True)
            try:
                value = await function(*args, **kwargs)
            except BaseException as exc:
                outcome = self.application_failure(span, exc)
                if external and outcome is not None:
                    self._store(operation, parameters, outcome)
                raise
            outcome = result_outcome(value)
            span.finish(outcome)
            if external:
                self._store(operation, parameters, outcome)
            return value
        except PyrecError as failure:
            self.faults.append(str(failure))
            if span.event["outcome"] is None:
                span.finish({"kind": "framework_error", "message": str(failure)})
            raise
        finally:
            if token is not None:
                SUPPRESS.reset(token)
            span.close()
