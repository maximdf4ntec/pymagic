from pyrec import resource
from tests.support import Fixture


class Cursor:
    def __init__(self, rows):
        self.rows = iter(rows)
        self.executed = []
        self.closed = False

    def execute(self, query):
        self.executed.append(query)
        return self

    def fetchone(self):
        return next(self.rows, None)

    def close(self):
        self.closed = True


METHODS = ("execute", "fetchone", "close")


class ResourceMatrixTests(Fixture):

    def test_resource_sequence_000(self):
        rows = []
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-0", methods=METHODS)
            self.assertIs(cursor.execute("query-0"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-0", methods=METHODS)
            self.assertIs(cursor.execute("query-0"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-0"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-0"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_001(self):
        rows = [1]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-1", methods=METHODS)
            self.assertIs(cursor.execute("query-1"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-1", methods=METHODS)
            self.assertIs(cursor.execute("query-1"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-1"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-1"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_002(self):
        rows = [1, 2]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-2", methods=METHODS)
            self.assertIs(cursor.execute("query-2"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-2", methods=METHODS)
            self.assertIs(cursor.execute("query-2"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-2"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-2"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_003(self):
        rows = [(101,), (102,)]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-3", methods=METHODS)
            self.assertIs(cursor.execute("query-3"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-3", methods=METHODS)
            self.assertIs(cursor.execute("query-3"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-3"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-3"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_004(self):
        rows = ['a', 'b', 'c']
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-4", methods=METHODS)
            self.assertIs(cursor.execute("query-4"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-4", methods=METHODS)
            self.assertIs(cursor.execute("query-4"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-4"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-4"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_005(self):
        rows = [b'a', b'b']
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-5", methods=METHODS)
            self.assertIs(cursor.execute("query-5"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-5", methods=METHODS)
            self.assertIs(cursor.execute("query-5"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-5"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-5"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_006(self):
        rows = [{'id': 1}, {'id': 2}]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-6", methods=METHODS)
            self.assertIs(cursor.execute("query-6"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-6", methods=METHODS)
            self.assertIs(cursor.execute("query-6"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-6"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-6"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_007(self):
        rows = [False, True]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-7", methods=METHODS)
            self.assertIs(cursor.execute("query-7"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-7", methods=METHODS)
            self.assertIs(cursor.execute("query-7"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-7"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-7"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_008(self):
        rows = [0, -1, 2]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-8", methods=METHODS)
            self.assertIs(cursor.execute("query-8"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-8", methods=METHODS)
            self.assertIs(cursor.execute("query-8"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-8"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-8"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_009(self):
        rows = [1.2, 2.4]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-9", methods=METHODS)
            self.assertIs(cursor.execute("query-9"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-9", methods=METHODS)
            self.assertIs(cursor.execute("query-9"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-9"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-9"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_010(self):
        rows = [[1], [2]]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-10", methods=METHODS)
            self.assertIs(cursor.execute("query-10"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-10", methods=METHODS)
            self.assertIs(cursor.execute("query-10"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-10"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-10"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_011(self):
        rows = [(None,), (False,)]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-11", methods=METHODS)
            self.assertIs(cursor.execute("query-11"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-11", methods=METHODS)
            self.assertIs(cursor.execute("query-11"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-11"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-11"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_012(self):
        rows = ['α', 'β']
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-12", methods=METHODS)
            self.assertIs(cursor.execute("query-12"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-12", methods=METHODS)
            self.assertIs(cursor.execute("query-12"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-12"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-12"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_013(self):
        rows = [10, 10, 20]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-13", methods=METHODS)
            self.assertIs(cursor.execute("query-13"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-13", methods=METHODS)
            self.assertIs(cursor.execute("query-13"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-13"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-13"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_014(self):
        rows = ['same', 'same']
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-14", methods=METHODS)
            self.assertIs(cursor.execute("query-14"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-14", methods=METHODS)
            self.assertIs(cursor.execute("query-14"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-14"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-14"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_015(self):
        rows = [{}, {'a': 1}]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-15", methods=METHODS)
            self.assertIs(cursor.execute("query-15"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-15", methods=METHODS)
            self.assertIs(cursor.execute("query-15"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-15"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-15"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_016(self):
        rows = [(1, 'x'), (2, 'y')]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-16", methods=METHODS)
            self.assertIs(cursor.execute("query-16"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-16", methods=METHODS)
            self.assertIs(cursor.execute("query-16"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-16"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-16"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_017(self):
        rows = [1208925819614629174706176, -1208925819614629174706176]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-17", methods=METHODS)
            self.assertIs(cursor.execute("query-17"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-17", methods=METHODS)
            self.assertIs(cursor.execute("query-17"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-17"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-17"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_018(self):
        rows = [[], [1, 2]]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-18", methods=METHODS)
            self.assertIs(cursor.execute("query-18"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-18", methods=METHODS)
            self.assertIs(cursor.execute("query-18"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-18"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-18"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_019(self):
        rows = [b'\x00', b'\xff']
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-19", methods=METHODS)
            self.assertIs(cursor.execute("query-19"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-19", methods=METHODS)
            self.assertIs(cursor.execute("query-19"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-19"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-19"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_020(self):
        rows = [set(), {1}]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-20", methods=METHODS)
            self.assertIs(cursor.execute("query-20"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-20", methods=METHODS)
            self.assertIs(cursor.execute("query-20"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-20"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-20"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_021(self):
        rows = [frozenset({1}), frozenset({2})]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-21", methods=METHODS)
            self.assertIs(cursor.execute("query-21"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-21", methods=METHODS)
            self.assertIs(cursor.execute("query-21"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-21"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-21"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_022(self):
        rows = [{'z': 1, 'a': 2}]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-22", methods=METHODS)
            self.assertIs(cursor.execute("query-22"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-22", methods=METHODS)
            self.assertIs(cursor.execute("query-22"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-22"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-22"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_023(self):
        rows = [1, 2, 3, 4, 5]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-23", methods=METHODS)
            self.assertIs(cursor.execute("query-23"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-23", methods=METHODS)
            self.assertIs(cursor.execute("query-23"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-23"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-23"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_024(self):
        rows = [False, 0, True, 1]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-24", methods=METHODS)
            self.assertIs(cursor.execute("query-24"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-24", methods=METHODS)
            self.assertIs(cursor.execute("query-24"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-24"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-24"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_025(self):
        rows = [(), (1,)]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-25", methods=METHODS)
            self.assertIs(cursor.execute("query-25"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-25", methods=METHODS)
            self.assertIs(cursor.execute("query-25"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-25"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-25"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_026(self):
        rows = ['', 'nonempty']
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-26", methods=METHODS)
            self.assertIs(cursor.execute("query-26"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-26", methods=METHODS)
            self.assertIs(cursor.execute("query-26"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-26"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-26"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_027(self):
        rows = [b'', b'one']
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-27", methods=METHODS)
            self.assertIs(cursor.execute("query-27"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-27", methods=METHODS)
            self.assertIs(cursor.execute("query-27"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-27"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-27"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_028(self):
        rows = [{'a': [1]}, {'a': [2]}]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-28", methods=METHODS)
            self.assertIs(cursor.execute("query-28"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-28", methods=METHODS)
            self.assertIs(cursor.execute("query-28"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-28"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-28"]["steps"])
        self.assertTrue(replayed.artifact["complete"])

    def test_resource_sequence_029(self):
        rows = [(b'a', 1), (b'b', 2)]
        originals = []
        def factory():
            cursor = Cursor(rows)
            originals.append(cursor)
            return cursor
        with self.session() as recorded:
            cursor = resource(factory, key="cursor-29", methods=METHODS)
            self.assertIs(cursor.execute("query-29"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        self.assertTrue(originals[0].closed)
        with self.session("replay") as replayed:
            cursor = resource(factory, key="cursor-29", methods=METHODS)
            self.assertIs(cursor.execute("query-29"), cursor)
            for row in rows:
                self.assertEqual(cursor.fetchone(), row)
            self.assertIsNone(cursor.fetchone())
            cursor.close()
        self.assertEqual(len(originals), 1)
        steps = recorded.resources["cursor-29"]["steps"]
        self.assertEqual(len(steps), len(rows) + 3)
        self.assertEqual([step["index"] for step in steps], list(range(len(steps))))
        self.assertEqual(steps, replayed.resources["cursor-29"]["steps"])
        self.assertTrue(replayed.artifact["complete"])
