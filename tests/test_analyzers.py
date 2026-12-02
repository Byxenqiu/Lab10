import unittest
from src.textcli.analyzers import Analyzer
from src.textcli.factories import create_replacer

class TestAnalyzers(unittest.TestCase):
    def test_analyzer(self):
        a = Analyzer("abc")
        a(create_replacer("a", "b"))
        self.assertEqual(len(a), 3)
        self.assertEqual(a.history(), ["replace('a' -> 'b')"])