import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"am.py"; s=importlib.util.spec_from_file_location("am",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class AmTests(unittest.TestCase):
    def test_length_and_envelope(self):
        x=m.modulate([0,0,0,0],10,100,0.5); self.assertEqual(len(x),4); self.assertEqual(len(m.envelope(x,2)),4)
    def test_bad_index_and_unnormalized_message(self):
        with self.assertRaises(ValueError): m.modulate([0],1,10,1.1)
        with self.assertRaises(ValueError): m.modulate([2],1,10,0.5)
if __name__ == "__main__": unittest.main()
