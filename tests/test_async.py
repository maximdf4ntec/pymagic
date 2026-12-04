import asyncio
import unittest
from pyrec import boundary, node, resource, current_session
from pyrec.errors import ResourceAccessError, ValidationError
from pyrec.values import canonical, encode
from tests.support import Fixture


class AsyncTests(unittest.IsolatedAsyncioTestCase):
    setUp = Fixture.setUp
    session = Fixture.session
    read = Fixture.read

    async def test_async_boundary_000(self):
        value = b"abc"
        executions = []
        @boundary(operation="async-0")
        async def dependency(argument):
            executions.append(argument)
            await asyncio.sleep(0)
            return value
        with self.session() as recorded:
            first = await dependency(0)
        with self.session("replay") as replayed:
            second = await dependency(0)
        self.assertEqual(executions, [0])
        self.assertEqual(canonical(encode(first)), canonical(encode(second)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertIsNone(current_session())

    async def test_async_boundary_001(self):
        value = bytes(range(256))
        executions = []
        @boundary(operation="async-1")
        async def dependency(argument):
            executions.append(argument)
            await asyncio.sleep(0)
            return value
        with self.session() as recorded:
            first = await dependency(1)
        with self.session("replay") as replayed:
            second = await dependency(1)
        self.assertEqual(executions, [1])
        self.assertEqual(canonical(encode(first)), canonical(encode(second)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertIsNone(current_session())

    async def test_async_boundary_002(self):
        value = []
        executions = []
        @boundary(operation="async-2")
        async def dependency(argument):
            executions.append(argument)
            await asyncio.sleep(0)
            return value
        with self.session() as recorded:
            first = await dependency(2)
        with self.session("replay") as replayed:
            second = await dependency(2)
        self.assertEqual(executions, [2])
        self.assertEqual(canonical(encode(first)), canonical(encode(second)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertIsNone(current_session())

    async def test_async_boundary_003(self):
        value = [1]
        executions = []
        @boundary(operation="async-3")
        async def dependency(argument):
            executions.append(argument)
            await asyncio.sleep(0)
            return value
        with self.session() as recorded:
            first = await dependency(3)
        with self.session("replay") as replayed:
            second = await dependency(3)
        self.assertEqual(executions, [3])
        self.assertEqual(canonical(encode(first)), canonical(encode(second)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertIsNone(current_session())

    async def test_async_boundary_004(self):
        value = [None, True, -2]
        executions = []
        @boundary(operation="async-4")
        async def dependency(argument):
            executions.append(argument)
            await asyncio.sleep(0)
            return value
        with self.session() as recorded:
            first = await dependency(4)
        with self.session("replay") as replayed:
            second = await dependency(4)
        self.assertEqual(executions, [4])
        self.assertEqual(canonical(encode(first)), canonical(encode(second)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertIsNone(current_session())

    async def test_async_boundary_005(self):
        value = ()
        executions = []
        @boundary(operation="async-5")
        async def dependency(argument):
            executions.append(argument)
            await asyncio.sleep(0)
            return value
        with self.session() as recorded:
            first = await dependency(5)
        with self.session("replay") as replayed:
            second = await dependency(5)
        self.assertEqual(executions, [5])
        self.assertEqual(canonical(encode(first)), canonical(encode(second)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertIsNone(current_session())

    async def test_async_boundary_006(self):
        value = (1,)
        executions = []
        @boundary(operation="async-6")
        async def dependency(argument):
            executions.append(argument)
            await asyncio.sleep(0)
            return value
        with self.session() as recorded:
            first = await dependency(6)
        with self.session("replay") as replayed:
            second = await dependency(6)
        self.assertEqual(executions, [6])
        self.assertEqual(canonical(encode(first)), canonical(encode(second)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertIsNone(current_session())

    async def test_async_boundary_007(self):
        value = (1, "a", False)
        executions = []
        @boundary(operation="async-7")
        async def dependency(argument):
            executions.append(argument)
            await asyncio.sleep(0)
            return value
        with self.session() as recorded:
            first = await dependency(7)
        with self.session("replay") as replayed:
            second = await dependency(7)
        self.assertEqual(executions, [7])
        self.assertEqual(canonical(encode(first)), canonical(encode(second)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertIsNone(current_session())

    async def test_async_boundary_008(self):
        value = {}
        executions = []
        @boundary(operation="async-8")
        async def dependency(argument):
            executions.append(argument)
            await asyncio.sleep(0)
            return value
        with self.session() as recorded:
            first = await dependency(8)
        with self.session("replay") as replayed:
            second = await dependency(8)
        self.assertEqual(executions, [8])
        self.assertEqual(canonical(encode(first)), canonical(encode(second)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertIsNone(current_session())

    async def test_async_boundary_009(self):
        value = {"a":1}
        executions = []
        @boundary(operation="async-9")
        async def dependency(argument):
            executions.append(argument)
            await asyncio.sleep(0)
            return value
        with self.session() as recorded:
            first = await dependency(9)
        with self.session("replay") as replayed:
            second = await dependency(9)
        self.assertEqual(executions, [9])
        self.assertEqual(canonical(encode(first)), canonical(encode(second)))
        self.assertTrue(recorded.artifact["complete"])
        self.assertTrue(replayed.artifact["complete"])
        self.assertIsNone(current_session())

    async def test_sibling_parentage(self):
        @boundary(operation="fetch")
        async def fetch(value):
            await asyncio.sleep(0)
            return value*2
        @node(name="worker")
        async def worker(value):
            return await fetch(value)
        @node(name="parent")
        async def parent():
            return await asyncio.gather(worker(1),worker(2))
        with self.session("trace") as traced:
            self.assertEqual(await parent(), [2,4])
        parent_event = next(e for e in traced.events if e["name"]=="parent")
        workers = [e for e in traced.events if e["name"]=="worker"]
        fetches = [e for e in traced.events if e["name"]=="fetch"]
        self.assertEqual(len(workers),2)
        self.assertTrue(all(e["parent"]==parent_event["id"] for e in workers))
        self.assertEqual({e["parent"] for e in fetches},{e["id"] for e in workers})
        self.assertEqual(len({e["task"] for e in workers}),2)
        self.assertLess(workers[1]["start_ns"],workers[0]["end_ns"])

    async def test_serial_async_resource(self):
        class Source:
            def __init__(self):
                self.values = iter([10,20,None])
            async def read(self):
                await asyncio.sleep(0)
                return next(self.values)
        calls = []
        def factory():
            calls.append(1)
            return Source()
        for mode in ("record","replay"):
            with self.session(mode):
                proxy=resource(factory,key="r",methods=("read",),async_methods=("read",))
                self.assertEqual(await proxy.read(),10)
                self.assertEqual(await proxy.read(),20)
                self.assertIsNone(await proxy.read())
        self.assertEqual(calls,[1])

    async def test_overlap_rejected(self):
        entered, release = asyncio.Event(), asyncio.Event()
        class Source:
            async def read(self):
                entered.set()
                await release.wait()
                return 7
        def factory():
            return Source()
        with self.assertRaises(ValidationError):
            with self.session():
                proxy=resource(factory,key="r",methods=("read",),async_methods=("read",))
                task=asyncio.create_task(proxy.read())
                await entered.wait()
                with self.assertRaises(ResourceAccessError):
                    await proxy.read()
                release.set()
                self.assertEqual(await task,7)
        self.assertFalse(self.read()["complete"])

    async def test_cancelled_node_is_incomplete(self):
        entered=asyncio.Event()
        @node(name="waiting")
        async def waiting():
            entered.set()
            await asyncio.Event().wait()
        with self.assertRaises(ValidationError):
            with self.session():
                task=asyncio.create_task(waiting())
                await entered.wait()
                task.cancel()
                with self.assertRaises(asyncio.CancelledError):
                    await task
        self.assertFalse(self.read()["complete"])

    async def test_child_outlives_parent(self):
        gate=asyncio.Event()
        tasks=[]
        @node(name="child")
        async def child():
            await gate.wait()
            return 1
        @node(name="parent")
        def parent():
            tasks.append(asyncio.create_task(child()))
            return "scheduled"
        with self.session("trace") as traced:
            parent()
            gate.set()
            await tasks[0]
        parent_event=next(e for e in traced.events if e["name"]=="parent")
        child_event=next(e for e in traced.events if e["name"]=="child")
        self.assertEqual(child_event["parent"],parent_event["id"])
        self.assertGreaterEqual(child_event["end_ns"],parent_event["end_ns"])

    async def test_async_exception_replay(self):
        calls=[]
        @boundary(operation="failure")
        async def failure():
            calls.append(1)
            await asyncio.sleep(0)
            raise ValueError("same")
        for mode in ("record","replay"):
            with self.session(mode):
                with self.assertRaisesRegex(ValueError,"same"):
                    await failure()
        self.assertEqual(calls,[1])
