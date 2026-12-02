import unittest
from src.textcli.factories import create_replacer, create_prefix_adder, create_word_filter

class TestFactories(unittest.TestCase):
    def test_replacer(self):
        f = create_replacer("a", "b")
        self.assertEqual(f("abc"), "bbc")

    def test_prefix_adder(self):
        f = create_prefix_adder("> ")
        self.assertEqual(f("line1\nline2"), "> line1\n> line2")

    def test_word_filter(self):
        f = create_word_filter(3)
        self.assertEqual(f("a ab abc abcd"), "abc abcd")