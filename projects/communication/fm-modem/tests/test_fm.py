import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"fm.py"; s=importlib.util.spec_from_file_location("fm",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class FmTests(unittest.TestCase):
    def test_round_trip_frequency_deviation(self):
        message=[0.5,-0.5,1.0,-1.0]
        wave=m.modulate(message,10,2,100)
        decoded=m.demodulate(wave,10,100,2)
        for actual, expected in zip(decoded,message[1:]): self.assertAlmostEqual(actual,expected)
    def test_rejects_aliasing_configuration(self):
        with self.assertRaises(ValueError): m.modulate([1],40,20,100)
if __name__ == "__main__": unittest.main()
