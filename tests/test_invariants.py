import builtins
import json
import types
from pyrec import Session, boundary, node, resource, open_file, patch_binding, current_session
from pyrec.errors import (ConfigurationError, OwnershipError, CaptureError, ReplayError,
                          ProtocolError, ResourceAccessError, ValidationError, ArtifactError)
from pyrec.artifacts import read_artifact, trajectory_tree
from pyrec.ownership import Project
from pyrec.values import encode, decode
from tests.support import Fixture
from tests.test_resource_matrix import Cursor, METHODS


class InvariantTests(Fixture):
    def test_ordinary_order_is_independent(self):
        @boundary(operation="double")
        def double(value):
            return value * 2
        with self.session():
            double(1)
            double(2)
        with self.session("replay"):
            self.assertEqual(double(2), 4)
            self.assertEqual(double(1), 2)

    def test_duplicates_reuse_first_and_count(self):
        values = iter([10, 20])
        @boundary(operation="next")
        def dependency():
            return next(values)
        with self.session() as recorded:
            self.assertEqual(dependency(), 10)
            self.assertEqual(dependency(), 20)
        entry = next(iter(recorded.calls.values()))
        self.assertTrue(entry["divergent"])
        self.assertEqual(entry["count"], 2)
        with self.session("replay"):
            self.assertEqual(dependency(), 10)
            self.assertEqual(dependency(), 10)

    def test_lookup_miss_fails_immediately(self):
        @boundary(operation="id")
        def identity(value):
            return value
        with self.session():
            identity(1)
        with self.assertRaises(ReplayError):
            with self.session("replay"):
                identity(2)
        self.assertFalse(self.read(self.output)["complete"])

    def test_caught_miss_then_exit_zero_still_fails(self):
        @boundary(operation="id")
        def identity(value):
            return value
        with self.session():
            identity(1)
        with self.assertRaises(ValidationError):
            with self.session("replay"):
                with self.assertRaises(ReplayError):
                    identity(2)
                raise SystemExit(0)

    def test_missing_call_fails_completion(self):
        @boundary(operation="id")
        def identity(value):
            return value
        with self.session():
            identity(1)
        with self.assertRaises(ValidationError):
            with self.session("replay"):
                pass
        with self.session("replay", strict=False):
            pass

    def test_binding_defaults_equivalent(self):
        @boundary(operation="sum")
        def add(a, b=2):
            return a+b
        with self.session():
            add(3)
        with self.session("replay"):
            self.assertEqual(add(b=2, a=3), 5)

    def test_mutated_input_keeps_precall_identity(self):
        @boundary(operation="append")
        def append(items):
            items.append(2)
            return len(items)
        with self.session():
            self.assertEqual(append([1]), 2)
        with self.session("replay"):
            value = [1]
            self.assertEqual(append(value), 2)
            self.assertEqual(value, [1])  # state mutation replay is not supported

    def test_nested_boundary_is_suppressed(self):
        @boundary(operation="inner")
        def inner():
            return 3
        @boundary(operation="outer")
        def outer():
            return inner()+1
        with self.session() as recorded:
            self.assertEqual(outer(), 4)
        self.assertEqual(len(recorded.calls), 1)
        with self.session("replay"):
            self.assertEqual(outer(), 4)

    def test_node_body_runs_again(self):
        count = []
        @node(name="node")
        def function():
            count.append(1)
            return len(count)
        with self.session():
            self.assertEqual(function(), 1)
        with self.session("replay"):
            self.assertEqual(function(), 2)

    def test_nested_trajectory(self):
        @boundary(operation="external")
        def external(value):
            return value+1
        @node(name="child", category="business")
        def child(value):
            return external(value)
        @node(name="parent")
        def parent():
            return child(4)
        with self.session("trace") as traced:
            self.assertEqual(parent(), 5)
        parent_event = traced.artifact["trajectory"][0]["children"][0]
        child_event = parent_event["children"][0]
        self.assertEqual(parent_event["name"], "parent")
        self.assertEqual(child_event["name"], "child")
        self.assertEqual(child_event["children"][0]["name"], "external")
        self.assertEqual(decode(child_event["metadata"]), {"category":"business"})

    def test_recursive_parentage(self):
        @node(name="recursive")
        def recurse(depth):
            return 0 if depth == 0 else 1+recurse(depth-1)
        with self.session("trace") as traced:
            self.assertEqual(recurse(4), 4)
        self.assertEqual(len(traced.events), 6)
        for first, second in zip(traced.events, traced.events[1:]):
            self.assertEqual(second["parent"], first["id"])

    def test_session_cleanup_after_node_exception(self):
        @node(name="bad")
        def bad():
            raise ValueError("expected")
        @node(name="good")
        def good():
            return 1
        with self.session("trace") as traced:
            with self.assertRaises(ValueError):
                bad()
            good()
        self.assertEqual(traced.events[2]["parent"], "0")
        self.assertIsNone(current_session())

    def test_session_single_use_and_no_nesting(self):
        session = self.session()
        with session:
            with self.assertRaises(ConfigurationError):
                with self.session():
                    pass
        with self.assertRaises(ConfigurationError):
            with session:
                pass

    def test_failed_session_enter_restores_context(self):
        with self.assertRaises(CaptureError):
            with self.session(launch={"bad":object()}):
                pass
        self.assertIsNone(current_session())
        with self.session():
            self.assertIsNotNone(current_session())

    def test_changed_root_outcome_fails(self):
        with self.assertRaises(SystemExit):
            with self.session():
                raise SystemExit(0)
        with self.assertRaises(ValidationError):
            with self.session("replay"):
                raise SystemExit(7)

    def test_recorded_root_exception_repeats(self):
        for mode in ("record", "replay"):
            with self.assertRaisesRegex(ValueError, "same"):
                with self.session(mode):
                    raise ValueError("same")
        self.assertTrue(self.read(self.output)["complete"])

    def test_resource_order_mismatch(self):
        def factory():
            return Cursor([1])
        with self.session():
            proxy = resource(factory, key="r", methods=METHODS)
            proxy.execute("sql")
            proxy.fetchone()
        with self.assertRaises(ProtocolError):
            with self.session("replay"):
                resource(factory, key="r", methods=METHODS).fetchone()

    def test_resource_parameter_mismatch(self):
        def factory():
            return Cursor([])
        with self.session():
            resource(factory, key="r", methods=METHODS).execute("sql")
        with self.assertRaises(ProtocolError):
            with self.session("replay"):
                resource(factory, key="r", methods=METHODS).execute("other")

    def test_resource_exhaustion_required_even_relaxed(self):
        def factory():
            return Cursor([1])
        with self.session():
            resource(factory, key="r", methods=METHODS).fetchone()
        with self.assertRaises(ValidationError):
            with self.session("replay", strict=False):
                resource(factory, key="r", methods=METHODS)

    def test_extra_resource_step_rejected(self):
        def factory():
            return Cursor([1,2])
        with self.session():
            resource(factory, key="r", methods=METHODS).fetchone()
        with self.assertRaises(ProtocolError):
            with self.session("replay"):
                proxy = resource(factory, key="r", methods=METHODS)
                proxy.fetchone()
                proxy.fetchone()

    def test_resource_exception_consumes_counter(self):
        class Source:
            def __init__(self):
                self.count = 0
            def read(self):
                self.count += 1
                if self.count == 1:
                    raise ValueError("first")
                return 42
        def factory():
            return Source()
        for mode in ("record", "replay"):
            with self.session(mode):
                proxy = resource(factory, key="r", methods=("read",))
                with self.assertRaises(ValueError):
                    proxy.read()
                self.assertEqual(proxy.read(), 42)

    def test_independent_resource_interleaving(self):
        def first():
            return Cursor([1,2])
        def second():
            return Cursor([10,20])
        with self.session():
            a = resource(first, key="a", methods=METHODS)
            b = resource(second, key="b", methods=METHODS)
            a.fetchone(); b.fetchone(); a.fetchone(); b.fetchone()
        with self.session("replay"):
            b = resource(second, key="b", methods=METHODS)
            a = resource(first, key="a", methods=METHODS)
            self.assertEqual([b.fetchone(), b.fetchone()], [10,20])
            self.assertEqual([a.fetchone(), a.fetchone()], [1,2])

    def test_resource_thread_guard(self):
        def factory():
            return Cursor([])
        with self.assertRaises(ResourceAccessError):
            with self.session():
                proxy = resource(factory, key="r", methods=METHODS)
                proxy._thread = -1
                proxy.fetchone()

    def test_original_object_not_patched(self):
        original = Cursor([1])
        keys, method = set(vars(original)), Cursor.fetchone
        def factory():
            return original
        with self.session():
            proxy = resource(factory, key="r", methods=METHODS)
            self.assertIsNot(proxy, original)
            proxy.fetchone()
        self.assertEqual(set(vars(original)), keys)
        self.assertIs(Cursor.fetchone, method)

    def test_local_alias_without_vendor_mutation(self):
        module = types.ModuleType("project")
        module.__file__ = str(self.directory / "project.py")
        module.convert = builtins.str
        for mode in ("record", "replay"):
            with self.session(mode):
                with patch_binding(module, "convert", operation="convert"):
                    self.assertEqual(module.convert(42), "42")
                    self.assertIs(builtins.str, str)
                self.assertIs(module.convert, str)

    def test_external_patch_and_dotted_path_rejected(self):
        original = json.dumps
        with self.assertRaises(OwnershipError):
            with self.session():
                with patch_binding(json, "dumps"):
                    pass
        module = types.ModuleType("project")
        module.__file__ = str(self.directory / "project.py")
        module.json = json
        with self.assertRaises(ConfigurationError):
            with self.session():
                with patch_binding(module, "json.dumps"):
                    pass
        self.assertIs(json.dumps, original)

    def test_ownership_excludes_dependencies_and_prefixes(self):
        project = Project([self.directory])
        for folder in (".venv", "venv", "site-packages", "vendor"):
            self.assertFalse(project.owns(self.directory/folder/"a.py"))
        self.assertTrue(project.owns(self.directory/"src"/"a.py"))
        sibling = self.directory.parent/(self.directory.name+"-other")/"a.py"
        self.assertFalse(project.owns(sibling))

    def test_symlink_escape(self):
        link = self.directory/"linked.py"
        try:
            link.symlink_to(self.directory.parent/"outside.py")
        except OSError as exc:
            self.skipTest(str(exc))
        self.assertFalse(Project([self.directory]).owns(link))

    def test_file_iteration_and_serial_reopen(self):
        path = self.directory/"input.txt"
        path.write_text("one\ntwo\n")
        for mode in ("record", "replay"):
            with self.session(mode) as session:
                with open_file(path) as stream:
                    self.assertEqual(list(stream), ["one\n","two\n"])
                with open_file(path) as stream:
                    self.assertEqual(stream.readline(), "one\n")
            self.assertEqual(len(session.resources), 2)

    def test_file_explicit_keys_for_two_handles(self):
        path = self.directory/"input.txt"
        path.write_text("abc")
        for mode in ("record", "replay"):
            with self.session(mode):
                with open_file(path, resource_key="a") as a:
                    with open_file(path, resource_key="b") as b:
                        self.assertEqual(a.read(1), "a")
                        self.assertEqual(b.read(), "abc")
                        self.assertEqual(a.read(), "bc")

    def test_file_invalid_seek_exception(self):
        path = self.directory/"input.txt"
        path.write_text("abc")
        for mode in ("record", "replay"):
            with self.session(mode):
                with open_file(path) as stream:
                    with self.assertRaises(ValueError):
                        stream.seek(-1)
                    self.assertEqual(stream.read(), "abc")

    def test_unsupported_output_invalidates(self):
        @boundary(operation="bad")
        def bad():
            return object()
        with self.assertRaises(CaptureError):
            with self.session():
                bad()
        self.assertFalse(self.read()["complete"])

    def test_cycle_and_depth_limit(self):
        cycle = []; cycle.append(cycle)
        with self.assertRaises(CaptureError):
            encode(cycle)
        value = None
        for _ in range(90):
            value = [value]
        with self.assertRaises(CaptureError):
            encode(value)

    def test_incomplete_and_trace_not_baselines(self):
        with self.session("trace", output=self.baseline):
            pass
        with self.assertRaises(ArtifactError):
            self.session("replay")
        self.baseline.write_text('{"format":')
        with self.assertRaises(ArtifactError):
            read_artifact(self.baseline)

    def test_no_live_return_aliases(self):
        @boundary(operation="list")
        def target():
            return [1]
        with self.session():
            target(); target()
        with self.session("replay"):
            first = target(); first.append(2)
            second = target()
            self.assertEqual(second, [1])
            self.assertIsNot(first, second)
