"""One observation in a reviewed, synthetic worktree. No expected values here."""
from contextlib import redirect_stdout
import csv
import io
import json
from pathlib import Path
import runpy
import sys


def observe(case):
    if case == "DOC-TYPO":
        return "CORRECT" if Path("title.txt").read_text().strip() == "Shipping" else "TYPO"

    app = runpy.run_path("app.py")
    if case.startswith(("REG-", "SPECIAL-")):
        area, amount = case.split("-")
        fee = app["shipping"](area, int(amount))
        if type(fee) is not int or fee < 0:
            return "INVALID-FEE"
        return "FREE" if fee == 0 else "PAID"
    if case.startswith("ACCESS-"):
        return "ALLOW" if app["allowed"](case == "ACCESS-ADMIN") else "DENY"

    name = "Ayu, Putri"
    if case == "CSV-PARSE":
        code, data = app["export"](name)
        try:
            rows = list(csv.reader(io.StringIO(data), strict=True))
        except csv.Error:
            rows = []
        return "ONE-FIELD" if code == 0 and rows == [[name]] else "INVALID-CSV"
    if case == "TEXT":
        return "SAME" if app["export"](name, "text") == (0, name) else "CHANGED"
    code, data = app["export"]("")
    if case == "EXIT":
        return "EXIT-2" if code == 2 else "WRONG-EXIT"
    if case == "ROWS":
        return "EMPTY" if not data else "HAS-DATA"
    raise ValueError("unknown check")


if __name__ == "__main__":
    case_id = sys.argv[1]
    # Keep application prints out of the observation channel, even on SystemExit.
    with redirect_stdout(sys.stderr):
        actual = observe(case_id)
    print(json.dumps({"id": case_id, "actual": actual}))
