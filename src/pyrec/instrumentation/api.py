"""Attribute-based node marking and explicit project boundary decorators."""
import functools
import inspect
from pyrec.models.context import ACTIVE
from pyrec.models.errors import ConfigurationError


def _decorate(function, operation, external, metadata):
    if not inspect.isfunction(function):
        raise ConfigurationError("decorators require Python functions")
    if operation is None:
        operation = function.__module__ + "." + function.__qualname__
    if type(operation) is not str or not operation:
        raise ConfigurationError("operation name must be nonempty")
    if inspect.iscoroutinefunction(function):
        @functools.wraps(function)
        async def wrapped(*args, **kwargs):
            session = ACTIVE.get()
            if session is None:
                return await function(*args, **kwargs)
            return await session.invoke_async(function, operation, args, kwargs,
                                              external=external, metadata=metadata)
    else:
        @functools.wraps(function)
        def wrapped(*args, **kwargs):
            session = ACTIVE.get()
            if session is None:
                return function(*args, **kwargs)
            return session.invoke(function, operation, args, kwargs,
                                  external=external, metadata=metadata)
    if external:
        wrapped.__pyrec_boundary__ = {"operation": operation}
    else:
        wrapped.__pyrec__ = {"id": operation, **metadata}
    return wrapped


def node(function=None, *, name=None, **metadata):
    def decorate(target):
        return _decorate(target, name, False, metadata)
    return decorate(function) if function is not None else decorate


def boundary(function=None, *, operation=None):
    def decorate(target):
        return _decorate(target, operation, True, {})
    return decorate(function) if function is not None else decorate
