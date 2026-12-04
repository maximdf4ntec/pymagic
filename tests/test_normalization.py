from pyrec import boundary
from pyrec.values import decode
from tests.support import Fixture


class NormalizationTests(Fixture):

    def test_parameter_exclusion_000(self):
        @boundary(operation="op-0")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-0":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(0, "original-0")
        with self.session("replay") as replayed:
            second = dependency(0, "changed-0")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-0")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":0})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-0")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_001(self):
        @boundary(operation="op-1")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-1":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(1, "original-1")
        with self.session("replay") as replayed:
            second = dependency(1, "changed-1")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-1")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":1})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-1")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_002(self):
        @boundary(operation="op-2")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-2":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(2, "original-2")
        with self.session("replay") as replayed:
            second = dependency(2, "changed-2")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-2")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":2})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-2")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_003(self):
        @boundary(operation="op-3")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-3":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(3, "original-3")
        with self.session("replay") as replayed:
            second = dependency(3, "changed-3")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-3")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":3})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-3")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_004(self):
        @boundary(operation="op-4")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-4":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(4, "original-4")
        with self.session("replay") as replayed:
            second = dependency(4, "changed-4")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-4")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":4})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-4")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_005(self):
        @boundary(operation="op-5")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-5":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(5, "original-5")
        with self.session("replay") as replayed:
            second = dependency(5, "changed-5")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-5")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":5})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-5")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_006(self):
        @boundary(operation="op-6")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-6":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(6, "original-6")
        with self.session("replay") as replayed:
            second = dependency(6, "changed-6")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-6")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":6})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-6")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_007(self):
        @boundary(operation="op-7")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-7":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(7, "original-7")
        with self.session("replay") as replayed:
            second = dependency(7, "changed-7")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-7")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":7})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-7")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_008(self):
        @boundary(operation="op-8")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-8":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(8, "original-8")
        with self.session("replay") as replayed:
            second = dependency(8, "changed-8")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-8")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":8})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-8")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_009(self):
        @boundary(operation="op-9")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-9":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(9, "original-9")
        with self.session("replay") as replayed:
            second = dependency(9, "changed-9")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-9")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":9})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-9")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_010(self):
        @boundary(operation="op-10")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-10":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(10, "original-10")
        with self.session("replay") as replayed:
            second = dependency(10, "changed-10")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-10")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":10})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-10")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_011(self):
        @boundary(operation="op-11")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-11":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(11, "original-11")
        with self.session("replay") as replayed:
            second = dependency(11, "changed-11")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-11")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":11})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-11")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_012(self):
        @boundary(operation="op-12")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-12":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(12, "original-12")
        with self.session("replay") as replayed:
            second = dependency(12, "changed-12")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-12")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":12})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-12")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_013(self):
        @boundary(operation="op-13")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-13":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(13, "original-13")
        with self.session("replay") as replayed:
            second = dependency(13, "changed-13")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-13")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":13})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-13")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_014(self):
        @boundary(operation="op-14")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-14":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(14, "original-14")
        with self.session("replay") as replayed:
            second = dependency(14, "changed-14")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-14")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":14})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-14")
        self.assertTrue(replayed.artifact["complete"])

    def test_parameter_exclusion_015(self):
        @boundary(operation="op-15")
        def dependency(stable, volatile):
            return {"stable":stable, "original":volatile}
        rules = {"op-15":["volatile"]}
        with self.session(ignore=rules) as recorded:
            first = dependency(15, "original-15")
        with self.session("replay") as replayed:
            second = dependency(15, "changed-15")
        self.assertEqual(first, second)
        self.assertEqual(second["original"], "original-15")
        entry = next(iter(recorded.calls.values()))
        self.assertEqual(decode(entry["identity"]["parameters"]), {"stable":15})
        raw = decode(recorded.events[1]["parameters"])
        self.assertEqual(raw["volatile"], "original-15")
        self.assertTrue(replayed.artifact["complete"])
