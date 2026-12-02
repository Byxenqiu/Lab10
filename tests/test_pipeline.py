import unittest
from src.textcli.pipeline import Processor
from src.textcli.factories import create_prefix_adder

class TestPipeline(unittest.TestCase):
    def test_processor(self):
        p = Processor([create_prefix_adder("+ ")])
        self.assertEqual(p.process("x"), "+ x")
        self.assertEqual(len(p), 1)