from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from am import modulate, envelope
message = [0.5, 0.0, -0.5, 0.0] * 4
signal = modulate(message, 10, 100, 0.8)
print(f"samples={len(signal)}, envelope samples={len(envelope(signal, 10))}")
