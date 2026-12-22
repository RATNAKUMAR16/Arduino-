from math import sqrt

def modulate(bits: str, scheme: str) -> list[complex]:
    if not bits or any(bit not in "01" for bit in bits):
        raise ValueError("bits must be a non-empty binary string")
    if scheme == "BPSK":
        return [1+0j if bit == "0" else -1+0j for bit in bits]
    if scheme == "QPSK":
        if len(bits) % 2:
            raise ValueError("QPSK requires an even number of bits")
        mapping = {"00": complex(1,1), "01": complex(-1,1), "11": complex(-1,-1), "10": complex(1,-1)}
        return [mapping[bits[i:i+2]] / sqrt(2) for i in range(0, len(bits), 2)]
    raise ValueError("scheme must be BPSK or QPSK")

def demodulate(symbols: list[complex], scheme: str) -> str:
    if scheme == "BPSK":
        return "".join("0" if symbol.real >= 0 else "1" for symbol in symbols)
    if scheme == "QPSK":
        mapping = {(1,1):"00", (-1,1):"01", (-1,-1):"11", (1,-1):"10"}
        return "".join(mapping[(1 if s.real >= 0 else -1, 1 if s.imag >= 0 else -1)] for s in symbols)
    raise ValueError("scheme must be BPSK or QPSK")
