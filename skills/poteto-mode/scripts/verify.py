"""Run an explicitly listed, reviewed CMake project in a disposable Linux sandbox."""

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

PROFILES = {
    "debug": [],
    "release": ["-DCMAKE_BUILD_TYPE=Release"],
    "asan": ["-DCMAKE_CXX_FLAGS=-fsanitize=address,undefined -fno-omit-frame-pointer"],
    "tsan": ["-DCMAKE_CXX_FLAGS=-fsanitize=thread -fno-omit-frame-pointer"],
}
SOURCE = re.compile(r"(?i)(CMakeLists\.txt|.+\.(c|cc|cpp|cxx|h|hh|hpp|hxx|ipp|inl|cmake))")
PRIVATE = re.compile(r"(?i)(^|[._-])(prod(uction)?|secrets?|credentials?|keys?|certs?|private[-_]key)([._-]|$)")


def snapshot(files, dest):
    for raw in files:
        path = Path(raw)
        if (path.is_absolute() or not SOURCE.fullmatch(path.name)
                or any(p.startswith(".") or PRIVATE.search(p) for p in path.parts)
                or any(p.is_symlink() for p in (path, *path.parents))
                or not path.is_file() or path.stat().st_nlink != 1):
            raise ValueError(f"Expected a regular project source file: {raw}")
        target = dest / path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
    if not (dest / "CMakeLists.txt").is_file():
        raise ValueError("Include the root CMakeLists.txt")


def sandbox(src, profile):
    cmd = ["/usr/bin/bwrap", "--unshare-all", "--new-session", "--die-with-parent",
           "--cap-drop", "ALL", "--clearenv", "--setenv", "PATH", "/usr/bin:/bin",
           "--setenv", "HOME", "/tmp", "--setenv", "UBSAN_OPTIONS", "halt_on_error=1",
           "--proc", "/proc", "--dev", "/dev", "--tmpfs", "/tmp", "--tmpfs", "/build"]
    for directory in ("/usr", "/bin", "/lib", "/lib64"):
        if Path(directory).is_dir():
            cmd.extend(["--ro-bind", directory, directory])
    return cmd + ["--ro-bind", str(src), "/src", "--chdir", "/build", "--",
                  "/bin/sh", "-ec", """
cmake -S /src -B . -DCMAKE_BUILD_TYPE=Debug -DCMAKE_EXPORT_COMPILE_COMMANDS=ON \
    -DFETCHCONTENT_FULLY_DISCONNECTED=ON "$@"
cmake --build . --parallel 2
ctest --no-tests=error --output-on-failure --timeout 60 --output-junit results.xml
/usr/bin/python3 -I -c '
import xml.etree.ElementTree as ET
cases = list(ET.parse("results.xml").iter("testcase"))
if not cases or any(case.get("status") != "run" or case.find("skipped") is not None for case in cases):
    raise SystemExit("Incomplete test run")
'
""", "verify", *PROFILES[profile]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", choices=PROFILES, default="debug")
    parser.add_argument("files", nargs="+", help="Approved paths relative to the source root")
    args = parser.parse_args()
    try:
        with tempfile.TemporaryDirectory(dir="/tmp") as tmp:
            src = Path(tmp)
            snapshot(args.files, src)
            return subprocess.run(sandbox(src, args.profile), stdin=subprocess.DEVNULL,
                                  env={"PATH": "/usr/bin:/bin"}, timeout=600).returncode
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
