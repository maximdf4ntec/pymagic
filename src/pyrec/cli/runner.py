"""In-process script execution; imported-module/environment isolation is deferred."""
import runpy
import sys
from pathlib import Path
from pyrec.models.artifacts import read_artifact
from pyrec.models.errors import ConfigurationError
from pyrec.instrumentation.files import open_file
from pyrec.core.session import Session


def run_script(script, arguments=(), *, mode="record", output=None,
               baseline=None, project_roots=None, capture_files=False, strict=True):
    script = Path(script).resolve()
    if not script.is_file() or script.suffix != ".py":
        raise ConfigurationError("target must be an existing Python script")
    roots = [str(Path(root).resolve()) for root in (project_roots or [script.parent])]
    launch = {"script": str(script), "arguments": list(arguments),
              "project_roots": roots, "capture_files": bool(capture_files)}
    session = Session(mode, output=output, baseline=baseline, project_roots=roots,
                      launch=launch, strict=strict)
    session.project.require(script)
    old_argv, old_path = sys.argv, sys.path[:]
    try:
        sys.argv = [str(script), *arguments]
        sys.path.insert(0, str(script.parent))
        with session:
            runpy.run_path(str(script), run_name="__main__",
                           init_globals={"open": open_file} if capture_files else None)
    finally:
        sys.argv = old_argv
        sys.path[:] = old_path
    return session.artifact


def replay_script(baseline, *, output=None, strict=True):
    launch = read_artifact(baseline, baseline=True)["launch"]
    if not {"script", "arguments", "project_roots", "capture_files"} <= set(launch):
        raise ConfigurationError("baseline was not created by the script runner")
    return run_script(launch["script"], launch["arguments"], mode="replay",
                      baseline=baseline, output=output, strict=strict,
                      project_roots=launch["project_roots"], capture_files=launch["capture_files"])
