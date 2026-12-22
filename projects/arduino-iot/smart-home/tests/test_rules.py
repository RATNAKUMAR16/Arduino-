import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"rules.py"; s=importlib.util.spec_from_file_location("rules",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class RulesTests(unittest.TestCase):
    def test_alert(self): self.assertEqual(m.evaluate({"t":30},{"t":(10,25)}),["t: above range"])
    def test_missing_limits(self):
        with self.assertRaises(ValueError): m.evaluate({"t":20},{})
    def test_rejects_non_finite(self):
        with self.assertRaises(ValueError): m.evaluate({"t":float("nan")},{"t":(10,25)})
if __name__ == "__main__": unittest.main()
