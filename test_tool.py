import unittest
from digitfold import convert


class Tests(unittest.TestCase):
    def test_basic(self):
        self.assertTrue(convert("a۱۲٣") == "a123")

    def test_boundary(self):
        self.assertTrue(convert("12", True) == "۱۲")

    def test_additional(self):
        self.assertTrue(convert("½") == "½")
