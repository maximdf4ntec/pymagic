"""Count physical source lines without bytecode, dependencies, or reports."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {"__pycache__", ".git", ".venv", "venv", "build", "dist"}
REPORTS = {"TEST_REPORT.md", "test-results.json", "LINE_COUNTS.json", "SHA256SUMS.txt"}
EXTENSIONS = {".py", ".toml", ".md", ".yml"}


def counts():
    files = {}
    for path in sorted(ROOT.rglob("*")):
        relative = path.relative_to(ROOT)
        if not path.is_file() or EXCLUDED.intersection(relative.parts) or path.name in REPORTS:
            continue
        if path.suffix in EXTENSIONS or path.name == ".gitignore":
            files[relative.as_posix()] = len(path.read_text(encoding="utf-8").splitlines())
    return files


if __name__ == "__main__":
    files = counts()
    total = sum(files.values())
    print(json.dumps({"total_lines": total, "files": files}, indent=2))
    if not 7000 <= total <= 9000:
        raise SystemExit("source size outside requested 7–9K range")
