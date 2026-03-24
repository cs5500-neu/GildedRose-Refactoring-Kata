# -*- coding: utf-8 -*-
import os
import sys
import unittest


def main() -> None:
    repo_root = os.path.abspath(os.path.dirname(__file__))
    python_dir = os.path.join(repo_root, "python")
    tests_dir = os.path.join(python_dir, "tests")

    sys.path.insert(0, python_dir)

    suite = unittest.defaultTestLoader.discover(start_dir=tests_dir, pattern="test_gilded_rose.py")
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    raise SystemExit(0 if result.wasSuccessful() else 1)


if __name__ == "__main__":
    main()

