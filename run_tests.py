import subprocess, sys

failed = False
for name in ("test_validate.py", "test_files.py", "test_progress.py", "test_db.py", "test_eval.py", "test_compare.py", "test_rules.py"):
    r = subprocess.run([sys.executable, name], capture_output=True, text=True)
    print(f"{name}: {'ok' if r.returncode == 0 else 'FAILED'}")
    if r.returncode:
        failed = True
        print(r.stdout + r.stderr)
sys.exit(1 if failed else 0)
