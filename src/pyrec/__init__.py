"""An intentionally small runnable foundation."""
from pyrec.instrumentation.api import node, boundary
from pyrec.instrumentation.bindings import patch_binding
from pyrec.models.context import current_session
from pyrec.instrumentation.files import open_file
from pyrec.instrumentation.resources import resource
from pyrec.core.session import Session
__version__ = "0.1.0"
__all__ = ["Session", "node", "boundary", "resource", "open_file", "patch_binding", "current_session"]
