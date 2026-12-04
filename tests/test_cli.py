import contextlib
import io
import os
import subprocess
import sys
import unittest
from pyrec.cli import main
from pyrec.trace_cli import main as trace_main
from tests.support import Fixture, ROOT


class CliTests(Fixture):
    def invoke(self, function, args):
        stream=io.StringIO()
        with contextlib.redirect_stdout(stream),contextlib.redirect_stderr(stream):
            result=function(args)
        return result,stream.getvalue()

    def test_record_replay_and_trace_entries(self):
        script=self.script(
            "from pyrec import boundary,node\n"
            "@boundary(operation='service')\n"
            "def service():\n    print('REAL')\n    return 10\n"
            "@node(name='main')\n"
            "def main():\n    return service()+2\n"
            "print(main())\n")
        code,output=self.invoke(main,["record","-o",str(self.baseline),str(script)])
        self.assertEqual(code,0)
        self.assertIn("REAL",output)
        code,output=self.invoke(main,["replay",str(self.baseline),"-o",str(self.output)])
        self.assertEqual(code,0)
        self.assertNotIn("REAL",output)
        self.assertIn("12",output)
        code,_=self.invoke(trace_main,["-o",str(self.output),str(script)])
        self.assertEqual(code,0)
        artifact=self.read(self.output)
        self.assertEqual(artifact["mode"],"trace")
        self.assertEqual(artifact["trajectory"][0]["children"][0]["name"],"main")

    def test_argv_and_path_restored(self):
        script=self.script("import sys\nprint(sys.argv[1:])\nraise ValueError('failure')\n")
        old_argv,old_path=sys.argv,sys.path[:]
        code,output=self.invoke(main,["record","-o",str(self.baseline),str(script),"a","--flag"])
        self.assertEqual(code,1)
        self.assertIn("['a', '--flag']",output)
        self.assertIs(sys.argv,old_argv)
        self.assertEqual(sys.path,old_path)

    def test_nonzero_exit_and_changed_exit(self):
        script=self.script("raise SystemExit(7)\n")
        code,_=self.invoke(main,["record","-o",str(self.baseline),str(script)])
        self.assertEqual(code,7)
        code,_=self.invoke(main,["replay",str(self.baseline),"-o",str(self.output)])
        self.assertEqual(code,7)
        script.write_text("raise SystemExit(0)\n")
        code,_=self.invoke(main,["replay",str(self.baseline),"-o",str(self.output)])
        self.assertEqual(code,2)
        self.assertFalse(self.read(self.output)["complete"])

    def test_missing_script_and_bad_baseline(self):
        code,_=self.invoke(main,["record","-o",str(self.baseline),str(self.directory/"missing.py")])
        self.assertEqual(code,2)
        self.baseline.write_text("bad json")
        code,_=self.invoke(main,["replay",str(self.baseline),"-o",str(self.output)])
        self.assertEqual(code,2)

    def test_files_replay_after_deletion(self):
        path=self.directory/"input.txt"
        path.write_text("first\nsecond\n")
        script=self.script("import sys\nwith open(sys.argv[1]) as stream:\n    print(stream.readline())\n    print(stream.readline())\n")
        code,_=self.invoke(main,["record","--capture-files","-o",str(self.baseline),str(script),str(path)])
        self.assertEqual(code,0)
        path.unlink()
        code,output=self.invoke(main,["replay",str(self.baseline),"-o",str(self.output)])
        self.assertEqual(code,0)
        self.assertIn("first",output)
        self.assertIn("second",output)
        self.assertFalse(path.exists())

    def test_no_baseline_overwrite(self):
        script=self.script("pass\n")
        self.invoke(main,["record","-o",str(self.baseline),str(script)])
        before=self.baseline.read_bytes()
        code,_=self.invoke(main,["replay",str(self.baseline),"-o",str(self.baseline)])
        self.assertEqual(code,2)
        self.assertEqual(self.baseline.read_bytes(),before)

    def test_cli_help(self):
        for function in (main,trace_main):
            with self.assertRaises(SystemExit) as error:
                self.invoke(function,["--help"])
            self.assertEqual(error.exception.code,0)


@unittest.skipIf(sys.platform=="emscripten","sandbox cannot spawn OS processes")
class ProcessCliTests(Fixture):
    def environment(self):
        return dict(os.environ,PYTHONPATH=str(ROOT/"src"))

    def test_fresh_process_record_and_replay(self):
        script=self.script("from pyrec import node\n@node(name='main')\ndef main():\n    return 1\nmain()\n")
        result=subprocess.run([sys.executable,"-m","pyrec","record","-o",str(self.baseline),str(script)],
                              env=self.environment(),capture_output=True,text=True,timeout=20)
        self.assertEqual(result.returncode,0,result.stderr)
        result=subprocess.run([sys.executable,"-m","pyrec","replay",str(self.baseline),"-o",str(self.output)],
                              env=self.environment(),capture_output=True,text=True,timeout=20)
        self.assertEqual(result.returncode,0,result.stderr)

    def test_fresh_process_async_trajectory(self):
        result=subprocess.run([sys.executable,"-m","pyrec.trace_cli","-o",str(self.output),str(ROOT/"examples/async_nodes.py")],
                              env=self.environment(),capture_output=True,text=True,timeout=20)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(self.read(self.output)["mode"],"trace")
