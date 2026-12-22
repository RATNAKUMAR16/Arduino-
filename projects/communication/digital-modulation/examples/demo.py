from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from modulation import modulate, demodulate
for scheme, bits in (("BPSK","0101"),("QPSK","00110110")):
    symbols=modulate(bits,scheme)
    print(f"{scheme}: {symbols} -> {demodulate(symbols,scheme)}")
