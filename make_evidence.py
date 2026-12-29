"""Creates real run logs: success, controlled failure, restored. Run: python make_evidence.py"""
import pathlib, subprocess, sys
from datetime import datetime, timezone

code = pathlib.Path("app/group_gift.py")
original = code.read_bytes()
good = b"shares[members[0]] += remainder"
assert good in original, "Source is not in the expected state"


def run(name, title):
    r = subprocess.run([sys.executable, "-B", "-m", "pytest", "-v", "-p", "no:cacheprovider"],
                       capture_output=True, text=True)
    text = (f"{title}\n{datetime.now(timezone.utc):%Y-%m-%d %H:%M UTC}\n"
            f"{r.stdout}{r.stderr}exit code: {r.returncode}\n")
    pathlib.Path("evidence", name).write_text(text, encoding="utf-8")
    print(text)


try:
    run("run_success.log", "LOCAL RUN: original code")
    code.write_bytes(original.replace(good, b"shares[members[-1]] += remainder"))
    run("run_failed.log", "LOCAL RUN: controlled failure (remainder given to last member)")
finally:
    code.write_bytes(original)
run("run_restored.log", "LOCAL RUN: code restored")
