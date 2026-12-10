"""Opt-in project-local open wrapper. builtins.open is never modified."""
import builtins
import os
from pyrec.models.context import ACTIVE, SUPPRESS
from pyrec.models.errors import ConfigurationError, ProtocolError
from pyrec.instrumentation.resources import acquire
from pyrec.models.values import digest, encode

FILE_METHODS = ("read", "readline", "readlines", "write", "writelines", "seek",
                "tell", "flush", "truncate", "close", "__enter__", "__next__")


def open_file(file, mode="r", buffering=-1, encoding=None, errors=None,
              newline=None, closefd=True, opener=None, *, resource_key=None):
    session = ACTIVE.get()
    options = dict(mode=mode, buffering=buffering, encoding=encoding, errors=errors,
                   newline=newline, closefd=closefd, opener=opener)
    if session is None or SUPPRESS.get():
        return builtins.open(file, **options)
    if type(file) is int or opener is not None or closefd is not True:
        raise ConfigurationError("descriptor and custom opener capture unsupported")
    path = os.fsdecode(os.fspath(file))
    parameters = {"file": path, **options}
    acquisition = digest(encode(parameters))
    if resource_key is None:
        count = session._acquisitions.get(acquisition, 0)
        previous = "file:" + acquisition + ":" + str(count-1)
        if count and not session.resource_proxies[previous].closed:
            session.fail(ProtocolError("overlapping identical opens require explicit keys"))
        session._acquisitions[acquisition] = count + 1
        resource_key = "file:" + acquisition + ":" + str(count)
    return acquire(session, lambda: builtins.open(path, **options), key=resource_key,
                   methods=FILE_METHODS, parameters=parameters, check_owner=False)
