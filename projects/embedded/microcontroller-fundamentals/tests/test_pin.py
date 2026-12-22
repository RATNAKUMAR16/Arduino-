import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"pin.py"; s=importlib.util.spec_from_file_location("pin",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class PinTests(unittest.TestCase):
    def test_write_after_configuration(self):
        pin=m.DigitalPin(); pin.configure_output(); pin.write(1); self.assertEqual(pin.read(),1)
    def test_write_before_configuration_fails(self):
        with self.assertRaises(RuntimeError): m.DigitalPin().write(1)
if __name__ == "__main__": unittest.main()
