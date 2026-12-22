import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"temperature.py"; s=importlib.util.spec_from_file_location("temperature",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class TemperatureTests(unittest.TestCase):
    def test_conversion_and_range(self):
        self.assertEqual(m.celsius_from_millivolts(250),25)
        self.assertEqual(m.classify(25,10,35),"within")
    def test_bad_scale(self):
        with self.assertRaises(ValueError): m.celsius_from_millivolts(250,0)
if __name__ == "__main__": unittest.main()
