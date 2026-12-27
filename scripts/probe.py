"""Execute just one enrolled unittest in an isolated Python process."""
from contextlib import redirect_stdout
import dis
import importlib
import json
from pathlib import Path
import secrets
import sys
import unittest


def run(path, class_name, method):
    # Do not read possibly stale .pyc files from another session. Python runs with -B.
    root = Path.cwd()
    sys.pycache_prefix = str(root / ".git/candice" / secrets.token_hex(12))
    if path.is_absolute() or ".." in path.parts or path.suffix != ".py":
        raise ValueError("invalid selector")
    base = path.parent
    while base != Path(".") and (base / "__init__.py").is_file():
        base = base.parent
    sys.path[:0] = [str(root / base), str(root / "src"), str(root)]
    name = ".".join(path.relative_to(base).with_suffix("").parts)
    module = importlib.import_module(name)
    if Path(module.__file__).resolve() != path.resolve():
        raise ImportError("unexpected test module")
    cls = getattr(module, class_name)
    if not issubclass(cls, unittest.TestCase) or not method.startswith("test"):
        raise ValueError("not a unittest")
    test = cls(method)
    result = unittest.TestResult()
    unittest.TestSuite([test]).run(result)
    if result.errors:
        raise RuntimeError("test setup or execution error")
    if (result.testsRun != 1 or result.skipped or result.expectedFailures
            or result.unexpectedSuccesses):
        return {"issue": "skipped"}
    if result.failures:
        return {"actual": "FAIL"}
    # A no-op method is not positive evidence. Indirect assertion helpers are
    # deliberately unsupported until a project supplies a reviewed oracle.
    if not any(i.opname == "LOAD_ASSERTION_ERROR" or
               (i.opname in ("LOAD_METHOD", "LOAD_ATTR") and str(i.argval).startswith("assert"))
               for i in dis.get_instructions(getattr(cls, method))):
        return {"issue": "skipped"}
    return {"actual": "PASS"}


if __name__ == "__main__":
    case, filename, cls, method = sys.argv[1:]
    with redirect_stdout(sys.stderr):
        data = run(Path(filename), cls, method)
    print(json.dumps({"id": case, **data}))
