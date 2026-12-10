"""
Python for Biologists - setup check.

Run this from the course folder, with the pybio environment ACTIVATED:

    conda activate pybio
    python setup/check_setup.py

Take a screenshot of the output and send it to the course organiser.
"""
import importlib
import platform
import sys
from pathlib import Path

OK, FAIL = "[ OK ]", "[FAIL]"
problems = 0

print("=" * 60)
print("Python for Biologists - setup check")
print("=" * 60)
print(f"Operating system : {platform.system()} {platform.release()}")
print(f"Python version   : {platform.python_version()}")
print(f"Python location  : {sys.executable}")
print()

# 1. Python version
if sys.version_info >= (3, 10):
    print(f"{OK} Python is 3.10 or newer")
else:
    print(f"{FAIL} Python is too old - did you activate the pybio environment?")
    problems += 1

# 2. Are we inside a conda environment called pybio?
if "pybio" in sys.executable:
    print(f"{OK} Running inside the 'pybio' environment")
else:
    print(f"{FAIL} Not running from the 'pybio' environment. Run: conda activate pybio")
    problems += 1

# 3. Packages
packages = ["numpy", "pandas", "matplotlib", "seaborn", "plotnine",
            "scipy", "openpyxl", "Bio", "jupyterlab"]
for name in packages:
    try:
        mod = importlib.import_module(name)
        version = getattr(mod, "__version__", "")
        print(f"{OK} {name:<11} {version}")
    except ImportError:
        print(f"{FAIL} {name:<11} is not installed")
        problems += 1

# 4. Course folder in a sensible place?
here = Path.cwd()
print()
print(f"Current folder   : {here}")
if " " in str(here):
    print("[WARN] The folder path contains spaces. This usually works, but a path")
    print("       without spaces (e.g. C:\\Users\\you\\pycourse) avoids problems.")
if "onedrive" in str(here).lower():
    print("[WARN] The folder is inside OneDrive. Syncing can lock files while")
    print("       Jupyter is using them. A folder outside OneDrive is safer.")
if (here / "data" / "reads.txt").exists():
    print(f"{OK} Course data folder found")
else:
    print(f"{FAIL} Cannot find data/reads.txt - run this script from the course folder")
    problems += 1

print()
if problems == 0:
    print("All good - see you on Day 1!")
else:
    print(f"{problems} problem(s) found. Please send this screenshot to the organiser.")
