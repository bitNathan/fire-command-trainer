import subprocess
import sys

subprocess.run(
    [sys.executable, "-m", "pytest"],
    check=True
)