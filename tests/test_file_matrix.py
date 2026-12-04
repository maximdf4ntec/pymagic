import builtins
from pyrec import open_file
from tests.support import Fixture


class FileMatrixTests(Fixture):

    def test_read_seek_deleted_input_000(self):
        content = ''
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(0)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(0), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_001(self):
        content = b''
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(0)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(0), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_002(self):
        content = 'a'
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(1)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(1), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_003(self):
        content = b'a'
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(1)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(1), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_004(self):
        content = 'a\nb\n'
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(2)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(2), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_005(self):
        content = b'a\nb\n'
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(2)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(2), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_006(self):
        content = 'hello world'
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(3)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(3), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_007(self):
        content = b'hello world'
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(3)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(3), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_008(self):
        content = 'αβγ\nδ'
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(4)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(4), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_009(self):
        content = b'\xce\xb1\xce\xb2\xce\xb3\n\xce\xb4'
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(4)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(4), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_010(self):
        content = '\x00\x01'
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(0)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(0), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_011(self):
        content = b'\x00\x01'
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(0)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(0), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_012(self):
        content = 'line1\nline2\nline3'
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(1)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(1), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_013(self):
        content = b'line1\nline2\nline3'
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(1)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(1), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_014(self):
        content = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(2)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(2), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_015(self):
        content = b'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(2)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(2), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_016(self):
        content = 'trailing\n'
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(3)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(3), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_017(self):
        content = b'trailing\n'
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(3)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(3), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_018(self):
        content = 'no-newline'
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(4)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(4), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_019(self):
        content = b'no-newline'
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(4)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(4), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_020(self):
        content = '🐍 python'
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(0)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(0), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_021(self):
        content = b'\xf0\x9f\x90\x8d python'
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(0)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(0), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_022(self):
        content = 'a\r\nb\r\n'
        path = self.directory / "input.dat"
        path.write_text(content, encoding="utf-8")
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "r", encoding="utf-8") as stream:
                prefix = stream.read(1)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "r", encoding="utf-8") as stream:
                self.assertEqual(stream.read(1), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_read_seek_deleted_input_023(self):
        content = b'a\r\nb\r\n'
        path = self.directory / "input.dat"
        path.write_bytes(content)
        original_open = builtins.open
        with self.session() as recorded:
            with open_file(path, "rb") as stream:
                prefix = stream.read(1)
                position = stream.tell()
                stream.seek(0)
                full = stream.read()
        path.unlink()
        with self.session("replay") as replayed:
            with open_file(path, "rb") as stream:
                self.assertEqual(stream.read(1), prefix)
                self.assertEqual(stream.tell(), position)
                stream.seek(0)
                self.assertEqual(stream.read(), full)
        self.assertFalse(path.exists())
        self.assertIs(builtins.open, original_open)
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])

    def test_write_replay_without_side_effect_000(self):
        path = self.directory / "output.txt"
        with self.session():
            with open_file(path, "w", encoding="utf-8") as stream:
                count = stream.write('')
                stream.flush()
        self.assertEqual(path.read_text(encoding="utf-8"), '')
        path.unlink()
        with self.session("replay"):
            with open_file(path, "w", encoding="utf-8") as stream:
                self.assertEqual(stream.write(''), count)
                stream.flush()
        self.assertFalse(path.exists())

    def test_write_replay_without_side_effect_001(self):
        path = self.directory / "output.txt"
        with self.session():
            with open_file(path, "w", encoding="utf-8") as stream:
                count = stream.write('hello')
                stream.flush()
        self.assertEqual(path.read_text(encoding="utf-8"), 'hello')
        path.unlink()
        with self.session("replay"):
            with open_file(path, "w", encoding="utf-8") as stream:
                self.assertEqual(stream.write('hello'), count)
                stream.flush()
        self.assertFalse(path.exists())

    def test_write_replay_without_side_effect_002(self):
        path = self.directory / "output.txt"
        with self.session():
            with open_file(path, "w", encoding="utf-8") as stream:
                count = stream.write('αβ')
                stream.flush()
        self.assertEqual(path.read_text(encoding="utf-8"), 'αβ')
        path.unlink()
        with self.session("replay"):
            with open_file(path, "w", encoding="utf-8") as stream:
                self.assertEqual(stream.write('αβ'), count)
                stream.flush()
        self.assertFalse(path.exists())

    def test_write_replay_without_side_effect_003(self):
        path = self.directory / "output.txt"
        with self.session():
            with open_file(path, "w", encoding="utf-8") as stream:
                count = stream.write('a\nb')
                stream.flush()
        self.assertEqual(path.read_text(encoding="utf-8"), 'a\nb')
        path.unlink()
        with self.session("replay"):
            with open_file(path, "w", encoding="utf-8") as stream:
                self.assertEqual(stream.write('a\nb'), count)
                stream.flush()
        self.assertFalse(path.exists())

    def test_write_replay_without_side_effect_004(self):
        path = self.directory / "output.txt"
        with self.session():
            with open_file(path, "w", encoding="utf-8") as stream:
                count = stream.write('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx')
                stream.flush()
        self.assertEqual(path.read_text(encoding="utf-8"), 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx')
        path.unlink()
        with self.session("replay"):
            with open_file(path, "w", encoding="utf-8") as stream:
                self.assertEqual(stream.write('xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'), count)
                stream.flush()
        self.assertFalse(path.exists())

    def test_write_replay_without_side_effect_005(self):
        path = self.directory / "output.txt"
        with self.session():
            with open_file(path, "w", encoding="utf-8") as stream:
                count = stream.write('\x00')
                stream.flush()
        self.assertEqual(path.read_text(encoding="utf-8"), '\x00')
        path.unlink()
        with self.session("replay"):
            with open_file(path, "w", encoding="utf-8") as stream:
                self.assertEqual(stream.write('\x00'), count)
                stream.flush()
        self.assertFalse(path.exists())
