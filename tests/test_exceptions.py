from pyrec import boundary
from pyrec.values import capture_exception, restore_exception
from tests.support import Fixture


class ExceptionTests(Fixture):

    def test_exception_roundtrip_and_replay_000(self):
        original = ValueError("message-0")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-0")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(ValueError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(ValueError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_001(self):
        original = TypeError("message-1")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-1")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(TypeError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(TypeError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_002(self):
        original = KeyError("message-2")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-2")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(KeyError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(KeyError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_003(self):
        original = IndexError("message-3")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-3")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(IndexError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(IndexError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_004(self):
        original = RuntimeError("message-4")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-4")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(RuntimeError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(RuntimeError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_005(self):
        original = AssertionError("message-5")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-5")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(AssertionError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(AssertionError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_006(self):
        original = ZeroDivisionError("message-6")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-6")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(ZeroDivisionError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(ZeroDivisionError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_007(self):
        original = OverflowError("message-7")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-7")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(OverflowError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(OverflowError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_008(self):
        original = EOFError("message-8")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-8")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(EOFError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(EOFError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_009(self):
        original = StopIteration("message-9")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-9")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(StopIteration) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(StopIteration) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_010(self):
        original = NotImplementedError("message-10")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-10")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(NotImplementedError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(NotImplementedError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_011(self):
        original = AttributeError("message-11")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-11")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(AttributeError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(AttributeError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_012(self):
        original = ImportError("message-12")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-12")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(ImportError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(ImportError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_013(self):
        original = OSError("message-13")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-13")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(OSError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(OSError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_014(self):
        original = FileNotFoundError("message-14")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-14")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(FileNotFoundError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(FileNotFoundError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_015(self):
        original = PermissionError("message-15")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-15")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(PermissionError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(PermissionError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_016(self):
        original = TimeoutError("message-16")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-16")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(TimeoutError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(TimeoutError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_017(self):
        original = FileExistsError("message-17")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-17")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(FileExistsError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(FileExistsError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_018(self):
        original = IsADirectoryError("message-18")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-18")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(IsADirectoryError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(IsADirectoryError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")

    def test_exception_roundtrip_and_replay_019(self):
        original = NotADirectoryError("message-19")
        restored = restore_exception(capture_exception(original))
        self.assertIs(type(restored), type(original))
        self.assertEqual(restored.args, original.args)
        calls = []
        @boundary(operation="error-19")
        def dependency():
            calls.append(1)
            raise original
        with self.session() as recorded:
            with self.assertRaises(NotADirectoryError) as first:
                dependency()
        with self.session("replay") as replayed:
            with self.assertRaises(NotADirectoryError) as second:
                dependency()
        self.assertEqual(calls, [1])
        self.assertEqual(first.exception.args, second.exception.args)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertEqual(replayed.events[1]["outcome"]["kind"], "raise")
