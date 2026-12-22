from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from monitor import monitor
print(monitor([20, 25, 28, 26, 22], low=23, high=27))
