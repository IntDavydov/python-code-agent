import unittest


def suite():
    # Looks for any file matching 'test_*.py' in the current directory
    loader = unittest.TestLoader()
    return loader.discover(start_dir=".", pattern="test_*.py")


if __name__ == "__main__":
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite())
