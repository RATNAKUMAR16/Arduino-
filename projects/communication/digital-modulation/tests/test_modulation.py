import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"modulation.py"; s=importlib.util.spec_from_file_location("modulation",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class ModulationTests(unittest.TestCase):
    def test_ideal_round_trip(self):
        for scheme,bits in (("BPSK","0101"),("QPSK","00110110")):
            self.assertEqual(m.demodulate(m.modulate(bits,scheme),scheme),bits)
    def test_qpsk_odd_bits(self):
        with self.assertRaises(ValueError): m.modulate("1","QPSK")
if __name__ == "__main__": unittest.main()
