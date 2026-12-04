"""Framework failures are distinct from recorded application exceptions."""

class PyrecError(Exception):
    """Base framework failure."""


class ConfigurationError(PyrecError):
    """Unsupported or invalid configuration."""


class OwnershipError(PyrecError):
    """Attempted instrumentation outside the project."""


class CaptureError(PyrecError):
    """An observation cannot be serialized faithfully."""


class ArtifactError(PyrecError):
    """Invalid, incompatible, or incomplete artifact."""


class ReplayError(PyrecError):
    """No ordinary interaction matches."""


class ProtocolError(PyrecError):
    """The next resource step does not match."""


class ResourceAccessError(ProtocolError):
    """Overlapping or cross-thread use of one resource."""


class ValidationError(PyrecError):
    """A completed replay differs from its baseline."""
