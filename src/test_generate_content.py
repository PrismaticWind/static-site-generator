import unittest

from src.generate_content import extract_title



class Test_generate_content(unittest.TestCase):
    def test_simple_h1(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_h1_with_extra_whitespace(self):
        self.assertEqual(extract_title("#  Hello "), "Hello")

    def test_no_h1(self):
        with self.assertRaises(Exception):
            extract_title("Hello")

    def test_h1_h2(self):
        self.assertEqual(extract_title("# Hello\n## from the other"), "Hello")

    def test_h2_raise_exception(self):
        with self.assertRaises(Exception):
            extract_title("## Hello")