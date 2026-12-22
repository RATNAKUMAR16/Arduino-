from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from fm import modulate, demodulate
message=[0.5,-0.5,1.0,-1.0]
wave=modulate(message,10,2,100)
print([round(x,3) for x in demodulate(wave,10,100,2)])
