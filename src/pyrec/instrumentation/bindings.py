"""Scoped direct project-module alias patching, without vendor mutation."""
from contextlib import contextmanager
import functools
import inspect
import types
from pyrec.models.context import ACTIVE
from pyrec.models.errors import ConfigurationError, OwnershipError


@contextmanager
def patch_binding(module, name, *, operation=None):
    session = ACTIVE.get()
    if session is None:
        raise ConfigurationError("patch_binding needs an active session")
    if not isinstance(module, types.ModuleType) or not getattr(module, "__file__", None):
        raise OwnershipError("owner must be a file-backed project module")
    session.project.require(module.__file__)
    if type(name) is not str or not name.isidentifier() or name.startswith("__"):
        raise ConfigurationError("binding must be a direct ordinary identifier")
    if name not in vars(module) or not callable(vars(module)[name]):
        raise ConfigurationError("binding is absent or not callable")
    original = vars(module)[name]
    operation = operation or module.__name__ + "." + name
    registered = []
    def adapter(*args, **kwargs):
        return original(*args, **kwargs)
    registered.append(adapter)
    if inspect.iscoroutinefunction(original):
        async def async_adapter(*args, **kwargs):
            return await original(*args, **kwargs)
        registered.append(async_adapter)
        @functools.wraps(original)
        async def replacement(*args, **kwargs):
            return await session.invoke_async(async_adapter, operation, args, kwargs, external=True)
    else:
        @functools.wraps(original)
        def replacement(*args, **kwargs):
            return session.invoke(adapter, operation, args, kwargs, external=True)
    for item in registered:
        session._binding_owners[item] = module.__file__
    setattr(module, name, replacement)
    try:
        yield replacement
    finally:
        for item in registered:
            session._binding_owners.pop(item, None)
        if vars(module).get(name) is not replacement:
            session.faults.append("binding changed during instrumentation")
            raise ConfigurationError("refusing to overwrite changed project binding")
        setattr(module, name, original)
