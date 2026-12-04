from pyrec import boundary
from pyrec.values import encode, canonical
from tests.support import Fixture


class BoundaryMatrixTests(Fixture):

    def test_boundary_value_000(self):
        value = None
        executions = []
        @boundary(operation="value-0")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-0")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_001(self):
        value = False
        executions = []
        @boundary(operation="value-1")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-1")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_002(self):
        value = True
        executions = []
        @boundary(operation="value-2")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-2")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_003(self):
        value = 0
        executions = []
        @boundary(operation="value-3")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-3")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_004(self):
        value = 1
        executions = []
        @boundary(operation="value-4")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-4")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_005(self):
        value = -1
        executions = []
        @boundary(operation="value-5")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-5")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_006(self):
        value = 2**100
        executions = []
        @boundary(operation="value-6")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-6")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_007(self):
        value = -(2**100)
        executions = []
        @boundary(operation="value-7")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-7")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_008(self):
        value = 0.0
        executions = []
        @boundary(operation="value-8")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-8")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_009(self):
        value = -0.0
        executions = []
        @boundary(operation="value-9")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-9")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_010(self):
        value = 1.25
        executions = []
        @boundary(operation="value-10")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-10")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_011(self):
        value = float("inf")
        executions = []
        @boundary(operation="value-11")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-11")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_012(self):
        value = float("-inf")
        executions = []
        @boundary(operation="value-12")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-12")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_013(self):
        value = float("nan")
        executions = []
        @boundary(operation="value-13")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-13")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_014(self):
        value = ''
        executions = []
        @boundary(operation="value-14")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-14")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_015(self):
        value = 'hello'
        executions = []
        @boundary(operation="value-15")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-15")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_016(self):
        value = 'שלום'
        executions = []
        @boundary(operation="value-16")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-16")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_017(self):
        value = '🐍'
        executions = []
        @boundary(operation="value-17")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-17")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_018(self):
        value = 'a\nb\t'
        executions = []
        @boundary(operation="value-18")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-18")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_019(self):
        value = b""
        executions = []
        @boundary(operation="value-19")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-19")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_020(self):
        value = b"abc"
        executions = []
        @boundary(operation="value-20")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-20")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_021(self):
        value = bytes(range(256))
        executions = []
        @boundary(operation="value-21")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-21")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_022(self):
        value = []
        executions = []
        @boundary(operation="value-22")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-22")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_023(self):
        value = [1]
        executions = []
        @boundary(operation="value-23")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-23")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_024(self):
        value = [None, True, -2]
        executions = []
        @boundary(operation="value-24")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-24")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_025(self):
        value = ()
        executions = []
        @boundary(operation="value-25")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-25")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_026(self):
        value = (1,)
        executions = []
        @boundary(operation="value-26")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-26")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_027(self):
        value = (1, "a", False)
        executions = []
        @boundary(operation="value-27")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-27")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_028(self):
        value = {}
        executions = []
        @boundary(operation="value-28")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-28")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_029(self):
        value = {"a":1}
        executions = []
        @boundary(operation="value-29")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-29")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_030(self):
        value = {1:"one",(2,):b"two"}
        executions = []
        @boundary(operation="value-30")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-30")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_031(self):
        value = set()
        executions = []
        @boundary(operation="value-31")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-31")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_032(self):
        value = {1,2,3}
        executions = []
        @boundary(operation="value-32")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-32")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_033(self):
        value = frozenset()
        executions = []
        @boundary(operation="value-33")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-33")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_034(self):
        value = frozenset({"x","y"})
        executions = []
        @boundary(operation="value-34")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-34")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_035(self):
        value = [{"nested":(1,2)},[b"x",None]]
        executions = []
        @boundary(operation="value-35")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-35")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_036(self):
        value = {"ordered":{"z":1,"a":2}}
        executions = []
        @boundary(operation="value-36")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-36")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_037(self):
        value = [[[[]]]]
        executions = []
        @boundary(operation="value-37")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-37")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_038(self):
        value = {"tuple":([], {})}
        executions = []
        @boundary(operation="value-38")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-38")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_039(self):
        value = {None:False}
        executions = []
        @boundary(operation="value-39")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-39")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_040(self):
        value = {False:"bool"}
        executions = []
        @boundary(operation="value-40")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-40")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_041(self):
        value = '\x00'
        executions = []
        @boundary(operation="value-41")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-41")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_042(self):
        value = b"\x00\xff"
        executions = []
        @boundary(operation="value-42")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-42")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_043(self):
        value = 1e-300
        executions = []
        @boundary(operation="value-43")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-43")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_044(self):
        value = 1e300
        executions = []
        @boundary(operation="value-44")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-44")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_045(self):
        value = [set([3,2,1])]
        executions = []
        @boundary(operation="value-45")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-45")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_046(self):
        value = {"unicode":"é漢字"}
        executions = []
        @boundary(operation="value-46")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-46")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_047(self):
        value = (frozenset({1,2}),b"x")
        executions = []
        @boundary(operation="value-47")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-47")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_048(self):
        value = {"a":[1,{"b":2}],"c":None}
        executions = []
        @boundary(operation="value-48")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-48")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_049(self):
        value = [float("inf"),float("-inf")]
        executions = []
        @boundary(operation="value-49")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-49")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_050(self):
        value = 2**63-1
        executions = []
        @boundary(operation="value-50")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-50")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_051(self):
        value = 2**63
        executions = []
        @boundary(operation="value-51")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-51")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_052(self):
        value = -2**63
        executions = []
        @boundary(operation="value-52")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-52")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_053(self):
        value = 2**53+1
        executions = []
        @boundary(operation="value-53")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-53")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_054(self):
        value = 5e-324
        executions = []
        @boundary(operation="value-54")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-54")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_055(self):
        value = -5e-324
        executions = []
        @boundary(operation="value-55")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-55")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_056(self):
        value = {"":[]}
        executions = []
        @boundary(operation="value-56")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-56")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_057(self):
        value = ((1,), (2,))
        executions = []
        @boundary(operation="value-57")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-57")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_058(self):
        value = [{}, {}, []]
        executions = []
        @boundary(operation="value-58")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-58")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_059(self):
        value = {"bytes":b"abc"}
        executions = []
        @boundary(operation="value-59")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-59")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_060(self):
        value = (True,1,1.0)
        executions = []
        @boundary(operation="value-60")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-60")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_061(self):
        value = {(1,2):[3]}
        executions = []
        @boundary(operation="value-61")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-61")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_062(self):
        value = {"escaped":"\\path"}
        executions = []
        @boundary(operation="value-62")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-62")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_063(self):
        value = frozenset({(1,2),(3,4)})
        executions = []
        @boundary(operation="value-63")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-63")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_064(self):
        value = [[],[[]]]
        executions = []
        @boundary(operation="value-64")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-64")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_065(self):
        value = {"none":None,"empty":""}
        executions = []
        @boundary(operation="value-65")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-65")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_066(self):
        value = b"\r\n"
        executions = []
        @boundary(operation="value-66")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-66")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_067(self):
        value = "line\r\n"
        executions = []
        @boundary(operation="value-67")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-67")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_068(self):
        value = ["é","e\u0301"]
        executions = []
        @boundary(operation="value-68")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-68")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])

    def test_boundary_value_069(self):
        value = {0:"zero",2:"two"}
        executions = []
        @boundary(operation="value-69")
        def dependency(argument):
            executions.append(argument)
            return value
        with self.session() as recorded:
            first = dependency("input")
        self.assertEqual(executions, ["input"])
        with self.session("replay") as replayed:
            second = dependency("input")
        self.assertEqual(executions, ["input"])
        self.assertEqual(canonical(encode(first)), canonical(encode(value)))
        self.assertEqual(canonical(encode(second)), canonical(encode(value)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(len(recorded.calls), 1)
        self.assertEqual(len(replayed.calls), 1)
        self.assertEqual(recorded.events[1]["parent"], "0")
        self.assertEqual(replayed.events[1]["parent"], "0")
        self.assertEqual(recorded.events[1]["name"], "value-69")
        self.assertEqual(recorded.events[1]["outcome"], replayed.events[1]["outcome"])
