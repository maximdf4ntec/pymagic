from pyrec.values import encode, decode, canonical, digest
from pyrec.errors import CaptureError, ArtifactError
from tests.support import Fixture


class ValueTests(Fixture):

    def test_value_round_trip_000(self):
        value = None
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_001(self):
        value = False
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_002(self):
        value = True
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_003(self):
        value = 0
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_004(self):
        value = 1
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_005(self):
        value = -1
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_006(self):
        value = 2**100
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_007(self):
        value = -(2**100)
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_008(self):
        value = 0.0
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_009(self):
        value = -0.0
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_010(self):
        value = 1.25
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_011(self):
        value = float("inf")
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_012(self):
        value = float("-inf")
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_013(self):
        value = float("nan")
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_014(self):
        value = ''
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_015(self):
        value = 'hello'
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_016(self):
        value = 'שלום'
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_017(self):
        value = '🐍'
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_018(self):
        value = 'a\nb\t'
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_019(self):
        value = b""
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_020(self):
        value = b"abc"
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_021(self):
        value = bytes(range(256))
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_022(self):
        value = []
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_023(self):
        value = [1]
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_024(self):
        value = [None, True, -2]
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_025(self):
        value = ()
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_026(self):
        value = (1,)
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_027(self):
        value = (1, "a", False)
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_028(self):
        value = {}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_029(self):
        value = {"a":1}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_030(self):
        value = {1:"one",(2,):b"two"}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_031(self):
        value = set()
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_032(self):
        value = {1,2,3}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_033(self):
        value = frozenset()
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_034(self):
        value = frozenset({"x","y"})
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_035(self):
        value = [{"nested":(1,2)},[b"x",None]]
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_036(self):
        value = {"ordered":{"z":1,"a":2}}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_037(self):
        value = [[[[]]]]
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_038(self):
        value = {"tuple":([], {})}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_039(self):
        value = {None:False}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_040(self):
        value = {False:"bool"}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_041(self):
        value = '\x00'
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_042(self):
        value = b"\x00\xff"
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_043(self):
        value = 1e-300
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_044(self):
        value = 1e300
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_045(self):
        value = [set([3,2,1])]
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_046(self):
        value = {"unicode":"é漢字"}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_047(self):
        value = (frozenset({1,2}),b"x")
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_048(self):
        value = {"a":[1,{"b":2}],"c":None}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_049(self):
        value = [float("inf"),float("-inf")]
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_050(self):
        value = 2**63-1
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_051(self):
        value = 2**63
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_052(self):
        value = -2**63
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_053(self):
        value = 2**53+1
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_054(self):
        value = 5e-324
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_055(self):
        value = -5e-324
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_056(self):
        value = {"":[]}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_057(self):
        value = ((1,), (2,))
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_058(self):
        value = [{}, {}, []]
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_059(self):
        value = {"bytes":b"abc"}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_060(self):
        value = (True,1,1.0)
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_061(self):
        value = {(1,2):[3]}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_062(self):
        value = {"escaped":"\\path"}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_063(self):
        value = frozenset({(1,2),(3,4)})
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_064(self):
        value = [[],[[]]]
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_065(self):
        value = {"none":None,"empty":""}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_066(self):
        value = b"\r\n"
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_067(self):
        value = "line\r\n"
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_068(self):
        value = ["é","e\u0301"]
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)

    def test_value_round_trip_069(self):
        value = {0:"zero",2:"two"}
        encoded = encode(value)
        restored = decode(encoded)
        self.assertIs(type(restored), type(value))
        self.assertEqual(canonical(encode(restored)), canonical(encoded))
        self.assertEqual(digest(encode(restored)), digest(encoded))
        self.assertEqual(len(digest(encoded)), 64)
        self.assertEqual(encoded, encode(value))
        self.assertIn("t", encoded)
        self.assertIsInstance(encoded, dict)
