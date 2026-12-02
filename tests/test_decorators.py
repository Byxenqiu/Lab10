import unittest
from src.textcli.decorators import count_calls

class TestDecorators(unittest.TestCase):
    def test_count_calls(self):
        @count_calls
        def dummy(): pass
        dummy()
        dummy()
        self.assertEqual(dummy.call_count, 2)