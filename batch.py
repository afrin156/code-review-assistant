"""Generate and validate tests for every .py file in a folder, and record real totals."""
import json
import sys
from pathlib import Path

import service

folder = Path(sys.argv[1] if len(sys.argv) > 1 else "samples")
results = []
for file in sorted(folder.glob("*.py")):
    code = file.read_text()
    tests = service.generate_tests(code)
    results.append({"file": file.name, "tests": service.count_tests(tests),
                    "passed": service.run_tests(code, tests)["passed"]})
    print(results[-1])

Path("report.json").write_text(json.dumps(results, indent=2))
print(f"Submissions: {len(results)} | Tests generated: {sum(r['tests'] for r in results)} | "
      f"Files with all tests passing: {sum(r['passed'] for r in results)}")
