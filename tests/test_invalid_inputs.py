from pyrec import Session, boundary, node, resource
from pyrec.values import decode, encode
from pyrec.normalization import ParameterRules
from pyrec.resources import method_names
from pyrec.errors import ArtifactError, CaptureError, ConfigurationError
from tests.support import Fixture


class InvalidInputTests(Fixture):

    def test_bad_payload_000(self):
        payload = {}
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_bad_payload_001(self):
        payload = []
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_bad_payload_002(self):
        payload = {"t":"unknown","v":[]}
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_bad_payload_003(self):
        payload = {"t":"bool","v":1}
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_bad_payload_004(self):
        payload = {"t":"int","v":"abc"}
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_bad_payload_005(self):
        payload = {"t":"none","v":0}
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_bad_payload_006(self):
        payload = {"t":"bytes","v":"%%%"}
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_bad_payload_007(self):
        payload = {"t":"tuple","v":0}
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_bad_payload_008(self):
        payload = {"t":"dict","v":[[1]]}
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_bad_payload_009(self):
        payload = {"t":"str","v":123}
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_bad_payload_010(self):
        payload = {"t":"float","v":"not-a-float"}
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_bad_payload_011(self):
        payload = {"t":"dict","v":[[{"t":"list","v":[]},{"t":"none"}]]}
        with self.assertRaises(ArtifactError):
            decode(payload)
        self.assertFalse(self.baseline.exists())

    def test_unsupported_value_000(self):
        value = object()
        with self.assertRaises(CaptureError):
            encode(value)
        self.assertFalse(self.output.exists())

    def test_unsupported_value_001(self):
        value = lambda:None
        with self.assertRaises(CaptureError):
            encode(value)
        self.assertFalse(self.output.exists())

    def test_unsupported_value_002(self):
        value = iter([1])
        with self.assertRaises(CaptureError):
            encode(value)
        self.assertFalse(self.output.exists())

    def test_unsupported_value_003(self):
        value = range(3)
        with self.assertRaises(CaptureError):
            encode(value)
        self.assertFalse(self.output.exists())

    def test_unsupported_value_004(self):
        value = memoryview(b"x")
        with self.assertRaises(CaptureError):
            encode(value)
        self.assertFalse(self.output.exists())

    def test_unsupported_value_005(self):
        value = complex(1,2)
        with self.assertRaises(CaptureError):
            encode(value)
        self.assertFalse(self.output.exists())

    def test_invalid_rules_000(self):
        rules = []
        with self.assertRaises(ConfigurationError):
            ParameterRules(rules)
        self.assertFalse(self.baseline.exists())

    def test_invalid_rules_001(self):
        rules = "rules"
        with self.assertRaises(ConfigurationError):
            ParameterRules(rules)
        self.assertFalse(self.baseline.exists())

    def test_invalid_rules_002(self):
        rules = {"op":"field"}
        with self.assertRaises(ConfigurationError):
            ParameterRules(rules)
        self.assertFalse(self.baseline.exists())

    def test_invalid_rules_003(self):
        rules = {1:["field"]}
        with self.assertRaises(ConfigurationError):
            ParameterRules(rules)
        self.assertFalse(self.baseline.exists())

    def test_invalid_rules_004(self):
        rules = {"op":[1]}
        with self.assertRaises(ConfigurationError):
            ParameterRules(rules)
        self.assertFalse(self.baseline.exists())

    def test_invalid_rules_005(self):
        rules = {"op":None}
        with self.assertRaises(ConfigurationError):
            ParameterRules(rules)
        self.assertFalse(self.baseline.exists())

    def test_invalid_resource_methods_000(self):
        declaration = []
        with self.assertRaises(ConfigurationError):
            method_names(declaration)
        self.assertFalse(self.output.exists())

    def test_invalid_resource_methods_001(self):
        declaration = "read"
        with self.assertRaises(ConfigurationError):
            method_names(declaration)
        self.assertFalse(self.output.exists())

    def test_invalid_resource_methods_002(self):
        declaration = [1]
        with self.assertRaises(ConfigurationError):
            method_names(declaration)
        self.assertFalse(self.output.exists())

    def test_invalid_resource_methods_003(self):
        declaration = ["read","read"]
        with self.assertRaises(ConfigurationError):
            method_names(declaration)
        self.assertFalse(self.output.exists())

    def test_invalid_resource_methods_004(self):
        declaration = ["_private"]
        with self.assertRaises(ConfigurationError):
            method_names(declaration)
        self.assertFalse(self.output.exists())

    def test_invalid_resource_methods_005(self):
        declaration = ["read.value"]
        with self.assertRaises(ConfigurationError):
            method_names(declaration)
        self.assertFalse(self.output.exists())

    def test_invalid_resource_methods_006(self):
        declaration = [""]
        with self.assertRaises(ConfigurationError):
            method_names(declaration)
        self.assertFalse(self.output.exists())

    def test_invalid_resource_methods_007(self):
        declaration = ["__dict__"]
        with self.assertRaises(ConfigurationError):
            method_names(declaration)
        self.assertFalse(self.output.exists())

    def test_invalid_resource_methods_008(self):
        declaration = ["has space"]
        with self.assertRaises(ConfigurationError):
            method_names(declaration)
        self.assertFalse(self.output.exists())

    def test_invalid_resource_methods_009(self):
        declaration = None
        with self.assertRaises(ConfigurationError):
            method_names(declaration)
        self.assertFalse(self.output.exists())

    def test_invalid_session_modes(self):
        with self.assertRaises(ConfigurationError):
            Session("unknown")
        with self.assertRaises(ConfigurationError):
            Session("replay")
        with self.assertRaises(ConfigurationError):
            Session("trace",baseline=self.baseline)

    def test_invalid_decorators(self):
        with self.assertRaises(ConfigurationError):
            node(object())
        def function():
            return 1
        for name in ("",123,False):
            with self.assertRaises(ConfigurationError):
                boundary(function,operation=name)

    def test_async_factory_rejected(self):
        async def factory():
            return object()
        with self.assertRaises(ConfigurationError):
            with self.session():
                resource(factory,key="r",methods=("read",))

    def test_changed_rules_rejected(self):
        with self.session(ignore={"op":["x"]}):
            pass
        with self.assertRaises(ConfigurationError):
            self.session("replay",ignore={})
