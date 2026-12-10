"""Typed JSON values with a deliberately small reconstruction contract."""
import base64
import builtins
import hashlib
import json

from .errors import ArtifactError, CaptureError

MAX_DEPTH = 80
EXCEPTIONS = {name: getattr(builtins, name) for name in (
    "Exception", "RuntimeError", "ValueError", "TypeError", "KeyError",
    "IndexError", "LookupError", "AssertionError", "ArithmeticError",
    "ZeroDivisionError", "OverflowError", "OSError", "FileNotFoundError",
    "PermissionError", "IsADirectoryError", "NotADirectoryError",
    "FileExistsError", "TimeoutError", "EOFError", "StopIteration",
    "NotImplementedError", "AttributeError", "ImportError",
)}


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True,
                      separators=(",", ":"), allow_nan=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def encode(value, active=None, depth=0):
    if depth > MAX_DEPTH:
        raise CaptureError("value nesting exceeds supported depth")
    kind = type(value)
    if value is None:
        return {"t": "none"}
    if kind is bool:
        return {"t": "bool", "v": value}
    if kind is int:
        return {"t": "int", "v": str(value)}
    if kind is float:
        return {"t": "float", "v": value.hex()}
    if kind is str:
        return {"t": "str", "v": value}
    if kind is bytes:
        return {"t": "bytes", "v": base64.b64encode(value).decode("ascii")}
    if kind not in (list, tuple, dict, set, frozenset):
        raise CaptureError("unsupported value type: " + kind.__name__)
    active = set() if active is None else active
    identity = id(value)
    if identity in active:
        raise CaptureError("cyclic value is unsupported")
    active.add(identity)
    try:
        if kind is dict:
            payload = [[encode(k, active, depth+1), encode(v, active, depth+1)]
                       for k, v in value.items()]
        else:
            payload = [encode(v, active, depth+1) for v in value]
            if kind in (set, frozenset):
                payload.sort(key=canonical)
        return {"t": kind.__name__, "v": payload}
    finally:
        active.remove(identity)


def decode(payload, depth=0):
    try:
        if depth > MAX_DEPTH or type(payload) is not dict:
            raise ValueError("invalid payload")
        tag = payload["t"]
        if tag == "none":
            if set(payload) != {"t"}:
                raise ValueError("extra fields")
            return None
        if set(payload) != {"t", "v"}:
            raise ValueError("unexpected fields")
        value = payload["v"]
        if tag == "bool" and type(value) is bool:
            return value
        if tag == "int" and type(value) is str:
            return int(value)
        if tag == "float" and type(value) is str:
            return float.fromhex(value)
        if tag == "str" and type(value) is str:
            return value
        if tag == "bytes" and type(value) is str:
            return base64.b64decode(value, validate=True)
        if type(value) is not list:
            raise ValueError("invalid container")
        if tag == "dict":
            result = {}
            for pair in value:
                if type(pair) is not list or len(pair) != 2:
                    raise ValueError("invalid mapping pair")
                key = decode(pair[0], depth+1)
                if key in result:
                    raise ValueError("duplicate mapping key")
                result[key] = decode(pair[1], depth+1)
            return result
        constructors = {"list": list, "tuple": tuple, "set": set, "frozenset": frozenset}
        if tag not in constructors:
            raise ValueError("unknown tag")
        return constructors[tag](decode(item, depth+1) for item in value)
    except (KeyError, ValueError, TypeError, OverflowError) as exc:
        raise ArtifactError("invalid encoded value") from exc


def result_outcome(value):
    return {"kind": "return", "value": encode(value)}


def capture_exception(exc):
    name = type(exc).__name__
    if EXCEPTIONS.get(name) is not type(exc):
        raise CaptureError("unsupported exception type: " + name)
    attrs = {}
    if isinstance(exc, OSError):
        for field in ("filename", "filename2"):
            value = getattr(exc, field, None)
            if value is not None:
                attrs[field] = encode(value)
    return {"kind": "raise", "type": name, "args": encode(exc.args), "attrs": attrs}


def restore_exception(outcome):
    try:
        cls = EXCEPTIONS[outcome["type"]]
        args = decode(outcome["args"])
        if type(args) is not tuple:
            raise ValueError("exception args must be tuple")
        exc = cls(*args)
        attrs = outcome.get("attrs", {})
        if type(attrs) is not dict:
            raise ValueError("invalid exception attributes")
        for field, value in attrs.items():
            if field not in ("filename", "filename2") or not isinstance(exc, OSError):
                raise ValueError("unsupported exception attribute")
            setattr(exc, field, decode(value))
        return exc
    except (KeyError, ValueError, TypeError) as exc:
        raise ArtifactError("invalid exception outcome") from exc


def validate_outcome(outcome, allow_resource=False):
    try:
        kind = outcome["kind"]
        if kind == "return":
            decode(outcome["value"])
        elif kind == "raise":
            restore_exception(outcome)
        elif kind != "resource_self" or not allow_resource:
            raise ArtifactError("unsupported outcome kind")
    except (KeyError, TypeError) as exc:
        raise ArtifactError("invalid outcome") from exc


def restore_outcome(outcome, resource=None):
    validate_outcome(outcome, allow_resource=resource is not None)
    if outcome["kind"] == "raise":
        raise restore_exception(outcome)
    if outcome["kind"] == "resource_self":
        return resource
    return decode(outcome["value"])
