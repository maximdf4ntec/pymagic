"""Explicit top-level ordinary parameter exclusions, not execution control."""
from pyrec.models.errors import ConfigurationError
from pyrec.models.values import encode, digest


class ParameterRules:
    def __init__(self, ignored=None):
        ignored = {} if ignored is None else ignored
        if type(ignored) is not dict:
            raise ConfigurationError("ignore rules must be a mapping")
        self.ignored = {}
        for operation, names in ignored.items():
            if type(operation) is not str or type(names) not in (list, tuple):
                raise ConfigurationError("invalid parameter ignore rule")
            if any(type(name) is not str for name in names):
                raise ConfigurationError("parameter names must be strings")
            self.ignored[operation] = tuple(sorted(set(names)))

    def config(self):
        return {key: list(value) for key, value in sorted(self.ignored.items())}

    def normalize(self, operation, parameters):
        ignored = self.ignored.get(operation, ())
        return encode({k: v for k, v in parameters.items() if k not in ignored})

    def identity(self, operation, parameters):
        payload = {"operation": operation, "parameters": self.normalize(operation, parameters)}
        return digest(payload), payload
