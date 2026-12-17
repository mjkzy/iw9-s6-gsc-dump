import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))
COMPILED = os.path.join(ROOT, "compiled")
DECOMPILED = os.path.join(ROOT, "decompiled")
USAGE = "usage: python decompile.py <gsc-tool.exe>"


def main():
    if len(sys.argv) != 2:
        print(USAGE)
        return 1

    gsc_tool = os.path.abspath(sys.argv[1])
    with tempfile.TemporaryDirectory() as work:
        result = subprocess.run([gsc_tool, "-m", "decomp", "-g", "iw9", "-s", "pc", COMPILED],
                                cwd=work, capture_output=True, text=True)
        failures = [line for line in result.stderr.splitlines() if line.strip()]

        output = os.path.join(work, "decompiled", "iw9")
        if not os.path.isdir(output):
            print(result.stdout + result.stderr)
            return 1

        if os.path.isdir(DECOMPILED):
            shutil.rmtree(DECOMPILED)
        shutil.move(output, DECOMPILED)

    total = sum(len(files) for _, _, files in os.walk(COMPILED))
    print(f"decompiled {total - len(failures)} of {total}")
    for line in failures:
        print("FAIL", line.replace(COMPILED.replace("\\", "/") + "/", ""))
    return 0 if not failures else 2


if __name__ == "__main__":
    sys.exit(main())
