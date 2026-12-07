from __future__ import annotations

import shutil
import subprocess
import tempfile
import textwrap
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SKETCH = ROOT / "firmware" / "sketches" / "JEXFYZ-V7.3" / "JEXFYZ-V7.3.ino"
HELPER_BEGIN = "// BEGIN HOST-TESTED PELTIER SOFT-START HELPERS"
HELPER_END = "// END HOST-TESTED PELTIER SOFT-START HELPERS"


class FirmwareSoftStartProfileTests(unittest.TestCase):
    def test_extracted_cpp_helpers_bound_each_step_and_handle_clock_rollover(self) -> None:
        source = SKETCH.read_text(encoding="utf-8")
        self.assertEqual(source.count(HELPER_BEGIN), 1)
        self.assertEqual(source.count(HELPER_END), 1)
        start = source.index(HELPER_BEGIN) + len(HELPER_BEGIN)
        end = source.index(HELPER_END, start)
        helpers = source[start:end].strip()
        self.assertIn("PELTIER_SOFT_START_MS = 12000UL", helpers)
        self.assertIn("PELTIER_SOFT_START_MS / 255UL", helpers)

        compiler = shutil.which("g++")
        if compiler is None:
            self.fail("g++ is required to compile the actual Firmware helper source")

        program = textwrap.dedent(
            f"""
            #include <cassert>
            #include <cstdint>
            using std::uint8_t;
            using std::uint32_t;
            {helpers}

            int main() {{
              assert(PELTIER_SOFT_START_MS == 12000UL);
              assert(PELTIER_SOFT_START_STEP_INTERVAL_MS == 47UL);
              assert(!peltierSoftStartStepDue(46U, 0U));
              assert(peltierSoftStartStepDue(47U, 0U));
              uint8_t duty = 0U;
              uint32_t lastStep = 100U;
              const auto advance = [&duty, &lastStep](uint32_t now) {{
                if (peltierSoftStartStepDue(now, lastStep)) {{
                  duty = nextPeltierSoftStartDuty(duty);
                  lastStep = now;
                }}
              }};
              advance(146U);
              assert(duty == 0U);
              advance(147U);
              assert(duty == 1U && lastStep == 147U);
              // A five-second stall adds one count, never 106.
              advance(5147U);
              assert(duty == 2U && lastStep == 5147U);
              advance(5193U);
              assert(duty == 2U);
              advance(5194U);
              assert(duty == 3U);
              uint32_t now = 5194U;
              while (duty < 255U) {{
                now += 47U;
                advance(now);
              }}
              assert(duty == 255U);
              assert(nextPeltierSoftStartDuty(255U) == 255U);
              assert(!peltierSoftStartStepDue(now, lastStep));
              const uint32_t wrapLast = 0xFFFFFFF0U;
              assert(!peltierSoftStartStepDue(wrapLast + 46U, wrapLast));
              assert(peltierSoftStartStepDue(wrapLast + 47U, wrapLast));
              return 0;
            }}
            """
        )
        with tempfile.TemporaryDirectory(prefix="jexfyz-softstart-") as temp_dir:
            temp = Path(temp_dir)
            cpp = temp / "soft_start_helpers_test.cpp"
            executable = temp / "soft_start_helpers_test"
            cpp.write_text(program, encoding="utf-8")
            compile_result = subprocess.run(
                [compiler, "-std=c++17", "-Wall", "-Wextra", "-Werror",
                 "-pedantic", str(cpp), "-o", str(executable)],
                capture_output=True, text=True, check=False, timeout=30,
            )
            self.assertEqual(
                compile_result.returncode, 0,
                compile_result.stdout + compile_result.stderr,
            )
            run_result = subprocess.run(
                [str(executable)], capture_output=True, text=True,
                check=False, timeout=10,
            )
            self.assertEqual(
                run_result.returncode, 0,
                run_result.stdout + run_result.stderr,
            )


if __name__ == "__main__":
    unittest.main()
