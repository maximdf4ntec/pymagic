"""Only explicit project roots are eligible. No external source is scanned."""
from pathlib import Path
from pyrec.models.errors import ConfigurationError, OwnershipError

EXCLUDED_PARTS = {".venv", "venv", "site-packages", "dist-packages", "vendor", ".git"}


class Project:
    def __init__(self, roots):
        self.roots = tuple(Path(root).resolve() for root in roots)
        if not self.roots or any(not root.is_dir() for root in self.roots):
            raise ConfigurationError("project roots must be existing directories")

    def owns(self, path):
        path = Path(path).resolve()
        for root in self.roots:
            try:
                relative = path.relative_to(root)
            except ValueError:
                continue
            if not EXCLUDED_PARTS.intersection(relative.parts):
                return True
        return False

    def require(self, path):
        if not self.owns(path):
            raise OwnershipError("instrumentation target outside project: " + str(path))

    def require_callable(self, function):
        code = getattr(function, "__code__", None)
        if code is None:
            raise OwnershipError("target must be a project-defined Python function")
        self.require(code.co_filename)
