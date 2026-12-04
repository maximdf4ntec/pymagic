"""Task-local invocation state."""
from contextvars import ContextVar
ACTIVE = ContextVar("pyrec_active", default=None)
PARENT = ContextVar("pyrec_parent", default=None)
SUPPRESS = ContextVar("pyrec_suppress", default=False)


def current_session():
    return ACTIVE.get()
