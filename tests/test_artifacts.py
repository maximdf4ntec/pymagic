import copy
from pyrec import boundary, resource
from pyrec.artifacts import validate_artifact, read_artifact, write_artifact
from pyrec.errors import ArtifactError
from tests.support import Fixture


class ArtifactTests(Fixture):
    def baseline_data(self):
        @boundary(operation="service")
        def service():
            return 12
        class Source:
            def read(self):
                return "row"
        def factory():
            return Source()
        with self.session():
            service()
            resource(factory, key="r", methods=("read",)).read()
        return self.read()

    def test_malformed_artifact_000(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["format"]="other"
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_001(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["mode"]="invalid"
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_002(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["complete"]=1
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_003(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["complete"]=False
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_004(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["mode"]="trace"
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_005(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["calls"]=[]
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_006(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["resources"]=[]
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_007(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["rules"]=[]
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_008(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["root"]=None
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_009(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["launch"]=[]
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_010(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["events"]=None
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_011(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["events"][1]["id"]=data["events"][0]["id"]
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_012(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["events"][1]["parent"]="absent"
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_013(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["events"][1]["parameters"]={}
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_014(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["events"][1]["outcome"]=None
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_015(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        next(iter(data["calls"].values()))["count"]=0
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_016(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        next(iter(data["calls"].values()))["count"]=True
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_017(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        next(iter(data["calls"].values()))["outcome"]={"kind":"invalid"}
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_018(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        next(iter(data["calls"].values()))["identity"]["operation"]="changed"
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_019(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["resources"]["r"]["key"]="other"
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_020(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["resources"]["r"]["steps"]={}
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_021(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["resources"]["r"]["methods"]="read"
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_022(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["resources"]["r"]["async_methods"]=["unknown"]
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_023(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["resources"]["r"]["acquisition"]={}
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_024(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["resources"]["r"]["steps"][0]["index"]=9
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_025(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["resources"]["r"]["steps"][0]["index"]=False
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_026(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["resources"]["r"]["steps"][0]["operation"]="unknown"
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_027(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["resources"]["r"]["steps"][0]["parameters"]={}
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_028(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        data["resources"]["r"]["steps"][0]["outcome"]={"kind":"raise","type":"NotAllowed"}
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)

    def test_malformed_artifact_029(self):
        data = self.baseline_data()
        original = copy.deepcopy(data)
        del data["resources"]["r"]["async_methods"]
        with self.assertRaises(ArtifactError):
            validate_artifact(data, baseline=True)
        self.assertEqual(validate_artifact(original, baseline=True), original)
        write_artifact(self.output, data)
        with self.assertRaises(ArtifactError):
            read_artifact(self.output, baseline=True)
