from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from temperature import celsius_from_millivolts, classify
temp = celsius_from_millivolts(250)
print(f"Modeled temperature: {temp:.1f} C ({classify(temp, 10, 35)} configured range)")
