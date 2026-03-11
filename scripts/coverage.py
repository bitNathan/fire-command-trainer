import subprocess
import sys

subprocess.run(
    [sys.executable, "-m", "coverage", "run", "-m", "pytest"],
    check=True
)

subprocess.run(
    [sys.executable, "-m", "coverage", "report"],
    check=True
)
