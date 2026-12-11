import subprocess
import sys
import time

STEPS = ["extract.py", "load.py", "transform.py", "checks.py"]

for step in STEPS:
    print(f"\n=== {step} ===")
    start = time.time()
    subprocess.run([sys.executable, step], check=True)
    print(f"--- {step} done in {time.time() - start:.1f}s")

print("\nPipeline finished")