"""One pytest function per process, including all its parameter rows."""
from contextlib import redirect_stdout
import dis
import json
import os
from pathlib import Path
import secrets
import sys


def run(path, cls, method):
    import pytest

    if path.is_absolute() or ".." in path.parts or not method.isidentifier() or not method.startswith("test"):
        raise ValueError("invalid selector")
    root = Path.cwd()
    if path.suffix != ".py" or not path.resolve().is_relative_to(root):
        raise ValueError("invalid path")
    sys.pycache_prefix = str(root / ".git/candice" / secrets.token_hex(12))
    sys.path[:0] = [str(root / "src"), str(root)]
    os.environ["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
    node = "::".join(p for p in (path.as_posix(), cls, method) if p)
    selected, passed = set(), set()
    issues = set()

    class Evidence:
        def pytest_collection_finish(self, session):
            for item in session.items:
                if (item.nodeid.split("[", 1)[0] != node or item.nodeid in selected
                        or Path(item.path).resolve() != path.resolve()):
                    issues.add("error")
                selected.add(item.nodeid)
                # Same conservative rule as unittest. A helper alone cannot prove an assertion.
                if not any(i.opname == "LOAD_ASSERTION_ERROR" or
                           (i.opname in ("LOAD_ATTR", "LOAD_METHOD", "LOAD_GLOBAL")
                            and (str(i.argval).startswith("assert") or i.argval in ("raises", "warns")))
                           for i in dis.get_instructions(item.obj)):
                    issues.add("weak")

        def pytest_deselected(self, items):
            if items:
                issues.add("weak")

        def pytest_runtest_makereport(self, item, call):
            if call.when == "call" and call.excinfo:
                if call.excinfo.errisinstance((AssertionError, pytest.fail.Exception)):
                    issues.add("assertion")
                elif not call.excinfo.errisinstance((pytest.skip.Exception, pytest.xfail.Exception)):
                    issues.add("error")

        def pytest_runtest_logreport(self, report):
            if report.skipped or hasattr(report, "wasxfail"):
                issues.add("weak")
            elif report.failed:
                issues.add("failed" if report.when == "call" else "error")
            elif report.when == "call":
                passed.add(report.nodeid)

    # The parent already captures both streams. Pytest's fd capture requires writable temp files.
    rc = pytest.main(["-q", "--tb=no", "--capture=no", "--assert=plain", "-p", "no:cacheprovider",
                      "-o", "addopts=", "--rootdir=.", "--", node], plugins=[Evidence()])
    if rc not in (0, 1, 5) or "error" in issues:
        raise RuntimeError("pytest execution error")
    if rc == 1 and {"assertion", "failed"} <= issues:
        return {"actual": "FAIL"}
    if rc == 1:
        raise RuntimeError("pytest incomplete")
    if rc or issues or not selected or selected != passed:
        return {"issue": "skipped"}
    return {"actual": "PASS"}


if __name__ == "__main__":
    case, filename, cls, method = sys.argv[1:]
    with redirect_stdout(sys.stderr):
        result = run(Path(filename), cls, method)
    print(json.dumps({"id": case, **result}))
