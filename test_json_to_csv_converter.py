import unittest
from json_to_csv_converter import records_to_csv
class T(unittest.TestCase):
    def test_union(self):
        out = records_to_csv([{"a":1},{"a":2,"b":{"x":1}}])
        self.assertTrue(out.startswith("a,b")); self.assertIn('"{""x"": 1}"', out)
if __name__ == "__main__": unittest.main()
