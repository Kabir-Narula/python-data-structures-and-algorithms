"""Run every example under code/ and report which ones fail.

Each example file tests itself with asserts in its ``__main__`` block, so a
zero exit status means it passed.
"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent


def main() -> int:
    files = sorted(p for p in ROOT.rglob("*.py") if p.name != "run_all.py")
    failed = []
    for path in files:
        result = subprocess.run(
            [sys.executable, path.name],
            cwd=path.parent,
            capture_output=True,
            text=True,
            timeout=120,
        )
        status = "ok" if result.returncode == 0 else "FAIL"
        print(f"{status:4}  {path.relative_to(ROOT)}")
        if result.returncode != 0:
            failed.append(path)
            print(result.stdout[-2000:], result.stderr[-2000:], sep="\n")
    print(f"\n{len(files) - len(failed)}/{len(files)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
