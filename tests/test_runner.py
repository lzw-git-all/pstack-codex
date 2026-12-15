import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RUNNER = Path(__file__).resolve().parents[1] / "skills/poteto-mode/scripts/verify.py"


class LinuxRunner(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="project with spaces ")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.source = "src dir/main.cpp"
        (self.root / "src dir").mkdir()
        (self.root / "omitted.cpp").write_text("not approved")
        (self.root / self.source).write_text(r"""
#include <fstream>
#include <string>
#include <net/if.h>
int main() {
    if (std::ifstream("/src/omitted.cpp")) return 1;
    if (std::ofstream("/src/added.cpp")) return 2;
    auto interfaces = if_nameindex();
    if (!interfaces) return 3;
    for (auto it = interfaces; it->if_index; ++it) {
        if (std::string(it->if_name) != "lo") return 4;
    }
    if_freenameindex(interfaces);
    return 0;
}
""")
        (self.root / "CMakeLists.txt").write_text("""
cmake_minimum_required(VERSION 3.20)
project(Check LANGUAGES CXX)
enable_testing()
add_executable(check "src dir/main.cpp")
""")

    def verify(self, *extra):
        result = subprocess.run([sys.executable, str(RUNNER), "CMakeLists.txt",
                                 self.source, *extra], cwd=self.root,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        self.assertFalse((self.root / "added.cpp").exists())
        self.assertFalse((self.root / "CMakeCache.txt").exists())
        return result

    def test_read_only_and_private_build(self):
        with (self.root / "CMakeLists.txt").open("a") as f:
            f.write("add_test(NAME isolation COMMAND check)\n")
        run = self.verify()
        self.assertEqual(run.returncode, 0, run.stdout)
        self.assertIn("100% tests passed", run.stdout)

    def test_failure_propagates(self):
        with (self.root / "CMakeLists.txt").open("a") as f:
            f.write("add_test(NAME broken COMMAND cmake -E false)\n")
        run = self.verify()
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("Failed", run.stdout)

    def test_no_tests_is_error(self):
        run = self.verify()
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("No tests were found", run.stdout)

    def test_disabled_test_is_incomplete(self):
        with (self.root / "CMakeLists.txt").open("a") as f:
            f.write("add_test(NAME ok COMMAND check)\n"
                    "add_test(NAME disabled COMMAND check)\n"
                    "set_tests_properties(disabled PROPERTIES DISABLED TRUE)\n")
        run = self.verify()
        self.assertNotEqual(run.returncode, 0)
        self.assertIn("Incomplete test run", run.stdout)

    def test_outside_inputs(self):
        (self.root / "alias.cpp").symlink_to("omitted.cpp")
        for path in ("../outside.cpp", "/tmp/outside.cpp", "alias.cpp", "prod.cpp", ".git"):
            with self.subTest(path=path):
                self.assertIn("Expected a regular project source file", self.verify(path).stdout)
