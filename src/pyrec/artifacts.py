"""A whole-run JSON format, not the full project's future event journal."""
import json
import os
import tempfile
from pathlib import Path
from .errors import ArtifactError
from .values import decode, digest, validate_outcome

FORMAT = "pyrec-foundation/1"
MAX_FILE_BYTES = 64 * 1024 * 1024


def write_artifact(path, artifact):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(artifact, indent=2, ensure_ascii=True, allow_nan=False) + "\n"
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         delete=False) as stream:
            temporary = stream.name
            stream.write(text)
            stream.flush()
        os.replace(temporary, path)
    finally:
        if temporary is not None and os.path.exists(temporary):
            os.unlink(temporary)


def validate_artifact(data, baseline=False):
    try:
        if type(data) is not dict or data.get("format") != FORMAT:
            raise ArtifactError("unknown artifact format")
        if data.get("mode") not in ("record", "replay", "trace"):
            raise ArtifactError("invalid mode")
        if type(data.get("complete")) is not bool:
            raise ArtifactError("invalid complete field")
        if baseline and (not data["complete"] or data["mode"] != "record"):
            raise ArtifactError("baseline must be a complete recording")
        for field in ("calls", "resources", "rules", "root", "launch"):
            if type(data.get(field)) is not dict:
                raise ArtifactError("invalid " + field)
        for key, entry in data["calls"].items():
            if digest(entry["identity"]) != key:
                raise ArtifactError("identity digest mismatch")
            if type(entry["count"]) is not int or entry["count"] < 1:
                raise ArtifactError("invalid count")
            if type(entry["identity"]["operation"]) is not str:
                raise ArtifactError("invalid operation")
            decode(entry["identity"]["parameters"])
            validate_outcome(entry["outcome"])
        for key, resource in data["resources"].items():
            if key != resource["key"] or type(resource["steps"]) is not list:
                raise ArtifactError("invalid resource")
            decode(resource["acquisition"])
            names = resource["methods"]
            if type(names) is not list or any(type(n) is not str for n in names):
                raise ArtifactError("invalid resource methods")
            async_names = resource["async_methods"]
            if type(async_names) is not list or any(n not in names for n in async_names):
                raise ArtifactError("invalid async methods")
            for index, step in enumerate(resource["steps"]):
                if type(step["index"]) is not int or step["index"] != index:
                    raise ArtifactError("noncontiguous resource counter")
                if step["operation"] not in names:
                    raise ArtifactError("undeclared method")
                decode(step["parameters"])
                validate_outcome(step["outcome"], allow_resource=True)
        if type(data.get("events")) is not list:
            raise ArtifactError("invalid events")
        seen = set()
        for event in data["events"]:
            if event["id"] in seen:
                raise ArtifactError("duplicate event ID")
            if event["parent"] is not None and event["parent"] not in seen:
                raise ArtifactError("parent must precede child")
            seen.add(event["id"])
            decode(event["parameters"])
            if data["complete"] and event.get("outcome") is None:
                raise ArtifactError("complete run contains pending invocation")
    except ArtifactError:
        raise
    except (KeyError, TypeError, ValueError) as exc:
        raise ArtifactError("malformed artifact") from exc
    return data


def read_artifact(path, baseline=False):
    try:
        path = Path(path)
        if path.stat().st_size > MAX_FILE_BYTES:
            raise ArtifactError("artifact too large")
        return validate_artifact(json.loads(path.read_text(encoding="utf-8")), baseline)
    except ArtifactError:
        raise
    except (OSError, ValueError, RecursionError) as exc:
        raise ArtifactError("cannot load artifact: " + str(path)) from exc


def trajectory_tree(events):
    nodes = {}
    roots = []
    for event in events:
        node = dict(event, children=[])
        if node["id"] in nodes:
            raise ArtifactError("duplicate tree ID")
        nodes[node["id"]] = node
        parent = node["parent"]
        if parent is None:
            roots.append(node)
        elif parent in nodes:
            nodes[parent]["children"].append(node)
        else:
            raise ArtifactError("missing tree parent")
    return roots
