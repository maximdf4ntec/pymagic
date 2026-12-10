"""A local resource proxy with one counter across declared methods."""
import inspect
import threading
from pyrec.models.context import ACTIVE, SUPPRESS
from pyrec.models.errors import ConfigurationError, ProtocolError, PyrecError, ResourceAccessError
from pyrec.models.values import canonical, encode, result_outcome, restore_outcome


def method_names(names):
    if type(names) not in (list, tuple) or not names:
        raise ConfigurationError("resource methods must be a nonempty list/tuple")
    for name in names:
        if type(name) is not str or not name.isidentifier():
            raise ConfigurationError("invalid resource method")
        if name.startswith("_") and name not in ("__enter__", "__next__"):
            raise ConfigurationError("private resource method unsupported")
    if len(set(names)) != len(names):
        raise ConfigurationError("duplicate resource method")
    return list(names)


class ResourceProxy:
    def __init__(self, session, entry, original=None):
        self._session = session
        self._entry = entry
        self._original = original
        self._index = 0
        self._busy = False
        self._closed = False
        self._thread = threading.get_ident()

    @property
    def closed(self):
        return self._closed

    @property
    def resource_key(self):
        return self._entry["key"]

    def __getattr__(self, name):
        if name not in self._entry["methods"]:
            raise AttributeError("resource method not declared: " + name)
        if name in self._entry["async_methods"]:
            async def call(*args, **kwargs):
                return await self._call_async(name, args, kwargs)
        else:
            def call(*args, **kwargs):
                return self._call(name, args, kwargs)
        return call

    def _begin(self, name, args, kwargs):
        session = self._session
        if threading.get_ident() != self._thread:
            session.fail(ResourceAccessError("resource used from another thread"))
        session.ensure_active()
        if self._busy:
            session.fail(ResourceAccessError("overlapping resource operations"))
        if self._closed or name not in self._entry["methods"]:
            session.fail(ProtocolError("closed resource or undeclared operation"))
        parameters = {"args": args, "kwargs": kwargs}
        encoded = encode(parameters)
        expected = None
        if session.mode == "replay":
            steps = session.baseline["resources"][self.resource_key]["steps"]
            if self._index >= len(steps):
                session.fail(ProtocolError("extra resource step"))
            expected = steps[self._index]
            if expected["operation"] != name or canonical(expected["parameters"]) != canonical(encoded):
                session.fail(ProtocolError("protocol mismatch at step " + str(self._index)))
        span = session.span(name, "resource", parameters,
                            {"resource": self.resource_key, "step": self._index})
        index = self._index
        self._index += 1
        self._busy = True
        return span, index, encoded, expected

    def _outcome(self, value):
        if value is self or (self._original is not None and value is self._original):
            return {"kind": "resource_self"}
        return result_outcome(value)

    def _finish(self, name, span, index, parameters, outcome):
        self._entry["steps"].append({"index": index, "operation": name,
                                      "parameters": parameters, "outcome": outcome})
        span.finish(outcome)
        if name == "close" and outcome["kind"] != "raise":
            self._closed = True

    def _call(self, name, args, kwargs):
        span, index, parameters, expected = self._begin(name, args, kwargs)
        token = SUPPRESS.set(True)
        try:
            if expected is not None:
                outcome = expected["outcome"]
                self._finish(name, span, index, parameters, outcome)
                return restore_outcome(outcome, self)
            try:
                value = getattr(self._original, name)(*args, **kwargs)
            except BaseException as exc:
                outcome = self._session.application_failure(span, exc)
                if outcome is not None:
                    self._finish(name, span, index, parameters, outcome)
                raise
            outcome = self._outcome(value)
            self._finish(name, span, index, parameters, outcome)
            return self if outcome["kind"] == "resource_self" else value
        except PyrecError as failure:
            self._session.faults.append(str(failure))
            if span.event["outcome"] is None:
                span.finish({"kind": "framework_error", "message": str(failure)})
            raise
        finally:
            SUPPRESS.reset(token)
            self._busy = False
            span.close()

    async def _call_async(self, name, args, kwargs):
        span, index, parameters, expected = self._begin(name, args, kwargs)
        token = SUPPRESS.set(True)
        try:
            if expected is not None:
                outcome = expected["outcome"]
                self._finish(name, span, index, parameters, outcome)
                return restore_outcome(outcome, self)
            try:
                value = await getattr(self._original, name)(*args, **kwargs)
            except BaseException as exc:
                outcome = self._session.application_failure(span, exc)
                if outcome is not None:
                    self._finish(name, span, index, parameters, outcome)
                raise
            outcome = self._outcome(value)
            self._finish(name, span, index, parameters, outcome)
            return self if outcome["kind"] == "resource_self" else value
        except PyrecError as failure:
            self._session.faults.append(str(failure))
            if span.event["outcome"] is None:
                span.finish({"kind": "framework_error", "message": str(failure)})
            raise
        finally:
            SUPPRESS.reset(token)
            self._busy = False
            span.close()

    def __enter__(self):
        return self._call("__enter__", (), {})

    def __exit__(self, exc_type, exc, traceback):
        self._call("close", (), {})
        return False

    def __iter__(self):
        return self

    def __next__(self):
        return self._call("__next__", (), {})


def acquire(session, factory, *, key, methods, async_methods=(), parameters=None, check_owner=True):
    session.ensure_active()
    names = method_names(methods)
    if type(async_methods) not in (list, tuple) or any(type(n) is not str for n in async_methods):
        raise ConfigurationError("invalid async method list")
    async_names = list(async_methods)
    if len(set(async_names)) != len(async_names) or any(n not in names for n in async_names):
        raise ConfigurationError("async methods must be unique declared methods")
    if type(key) is not str or not key:
        raise ConfigurationError("resource key must be a nonempty string")
    if key in session.resources:
        session.fail(ProtocolError("resource key already acquired"))
    if check_owner:
        session.project.require_callable(factory)
    parameters = {} if parameters is None else parameters
    encoded = encode(parameters)
    span = session.span("acquire:" + key, "acquisition", parameters)
    original = None
    try:
        if session.mode == "replay":
            expected = session.baseline["resources"].get(key)
            if expected is None:
                session.fail(ProtocolError("unknown resource: " + key))
            if (canonical(expected["acquisition"]) != canonical(encoded) or
                    expected["methods"] != names or expected["async_methods"] != async_names):
                session.fail(ProtocolError("resource acquisition differs"))
        else:
            token = SUPPRESS.set(True)
            try:
                original = factory()
                if inspect.isawaitable(original):
                    if inspect.iscoroutine(original):
                        original.close()
                    raise ConfigurationError("async factories are unsupported")
            finally:
                SUPPRESS.reset(token)
        entry = {"key": key, "methods": names, "async_methods": async_names,
                 "acquisition": encoded, "steps": []}
        proxy = ResourceProxy(session, entry, original)
        session.resources[key] = entry
        session.resource_proxies[key] = proxy
        span.finish({"kind": "acquired", "resource": key})
        return proxy
    except BaseException as exc:
        session.faults.append("resource acquisition failed: " + key)
        span.finish({"kind": "acquisition_error", "type": type(exc).__name__})
        raise
    finally:
        span.close()


def resource(factory, *, key, methods, async_methods=(), parameters=None):
    session = ACTIVE.get()
    if session is None or SUPPRESS.get():
        return factory()
    return acquire(session, factory, key=key, methods=methods,
                   async_methods=async_methods, parameters=parameters)
