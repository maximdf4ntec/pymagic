import json
import tempfile
import unittest
from pathlib import Path
from pyrec import Session

ROOT = Path(__file__).resolve().parents[1]


class Fixture(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)
        self.baseline = self.directory / "record.json"
        self.output = self.directory / "actual.json"

    def session(self, mode="record", **options):
        config = dict(output=self.baseline if mode == "record" else self.output,
                      project_roots=[ROOT, self.directory])
        if mode == "replay":
            config["baseline"] = self.baseline
        config.update(options)
        return Session(mode, **config)

    def read(self, path=None):
        return json.loads((path or self.baseline).read_text())

    def script(self, body):
        path = self.directory / "app.py"
        path.write_text(body)
        return path
