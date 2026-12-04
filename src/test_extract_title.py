import unittest
from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):

    def test_extract_title(self):
        title = extract_title("# this is a title #")


        self.assertEqual(title, "this is a title")
