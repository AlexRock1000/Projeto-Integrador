import os
import py_compile
import sys

def main(root):
    failures = []
    for dirpath, _, filenames in os.walk(root):
        for fn in filenames:
            if fn.endswith('.py'):
                path = os.path.join(dirpath, fn)
                try:
                    py_compile.compile(path, doraise=True)
                except Exception as e:
                    print(f"ERROR: {path} -> {e}")
                    failures.append(path)

    if failures:
        print(f"\n{len(failures)} file(s) failed to compile.")
        return 2
    print("All Python files compiled successfully.")
    return 0


if __name__ == '__main__':
    rc = main(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    sys.exit(rc)
