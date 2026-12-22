from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pin import DigitalPin
pin = DigitalPin(); pin.configure_output(); pin.write(1)
print(f"Mode={pin.mode}; modeled level={pin.read()}")
