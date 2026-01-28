# python
#!/usr/bin/env python3
"""
Minimal flexible entrypoint.

Usage:
  python main.py                 # auto-detect and run entry script/module
  python main.py --script path   # run a specific script file
  python main.py --module name   # run a specific module with -m
"""
import argparse
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).parent
SELF = Path(__file__).resolve()

def find_entry():
    # common script filenames
    for name in ("main.py", "app.py", "run.py"):
        p = ROOT / name
        if p.exists() and p.resolve() != SELF:
            return ("path", str(p))
    # look for a package directory with __main__.py
    for d in ROOT.iterdir():
        if d.is_dir() and (d / "__main__.py").exists() and d.resolve() != SELF.parent:
            return ("module", d.name)
    return None

def main():
    parser = argparse.ArgumentParser(description="Project entrypoint helper")
    parser.add_argument("--script", "-s", help="path to a script file to run")
    parser.add_argument("--module", "-m", help="module name to run (like -m MODULE)")
    args = parser.parse_args()

    try:
        if args.script:
            runpy.run_path(args.script, run_name="__main__")
            return
        if args.module:
            runpy.run_module(args.module, run_name="__main__", alter_sys=True)
            return

        entry = find_entry()
        if not entry:
            print("No entry script or package found in project root. Use --script or --module.")
            sys.exit(1)

        typ, val = entry
        if typ == "path":
            runpy.run_path(val, run_name="__main__")
        else:
            runpy.run_module(val, run_name="__main__", alter_sys=True)
    except Exception as exc:
        print(f"Error running entry: {exc}")
        raise

if __name__ == "__main__":
    main()
