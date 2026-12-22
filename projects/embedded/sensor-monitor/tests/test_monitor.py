import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"monitor.py"; s=importlib.util.spec_from_file_location("monitor",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class MonitorTests(unittest.TestCase):
    def test_hysteresis(self): self.assertEqual(m.monitor([20,27,25,23],23,27),[False,True,True,False])
    def test_threshold_order(self):
        with self.assertRaises(ValueError): m.monitor([],5,5)
if __name__ == "__main__": unittest.main()
