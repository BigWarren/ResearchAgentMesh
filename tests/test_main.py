"""Tests for main module."""

import unittest
from src.main import main


class TestMain(unittest.TestCase):
    """Test cases for main module."""

    def test_main(self):
        """Test main function runs without error."""
        # This is a basic test to ensure main() doesn't raise an exception
        try:
            main()
        except Exception as e:
            self.fail(f"main() raised {type(e).__name__} unexpectedly!")


if __name__ == "__main__":
    unittest.main()
