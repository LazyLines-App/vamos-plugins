#!/usr/bin/env python3
"""Run `claude plugin eval` on a plugin's saved cases.

The cases live outside the plugin, in evals/cases/<plugin>/, so the plugin folder that installs
and goes to Claude's plugin directory holds only the plugin (the directory takes 512 files at most).
`claude plugin eval` reads cases only from inside the plugin folder, so this copies the plugin to a
temporary folder, puts the cases beside it as evals/, and runs the eval there. Every argument after
the plugin name goes to `claude plugin eval` unchanged.

    python3 scripts/eval.py vamos --case loop-today-empty-board --runs 1 --ablation none --no-publish --trust-plugin
"""
import os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("vamos", "cracked-marketer"):
        sys.exit("usage: scripts/eval.py vamos|cracked-marketer [claude plugin eval args...]")
    name, args = sys.argv[1], sys.argv[2:]
    tmp = tempfile.mkdtemp(prefix=f"eval-{name}-")
    try:
        work = os.path.join(tmp, name)
        shutil.copytree(os.path.join(ROOT, "plugins", name), work, symlinks=True)
        shutil.copytree(os.path.join(ROOT, "evals", "cases", name), os.path.join(work, "evals"), symlinks=True)
        env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
        return subprocess.call(["claude", "plugin", "eval", ".", *args], cwd=work, env=env)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    sys.exit(main())
