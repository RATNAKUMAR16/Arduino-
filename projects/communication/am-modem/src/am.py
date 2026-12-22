from math import cos, isfinite, pi

def modulate(message: list[float], carrier_hz: float, sample_rate_hz: float,
             modulation_index: float) -> list[float]:
    if not message or carrier_hz <= 0 or sample_rate_hz <= carrier_hz or not 0 <= modulation_index <= 1:
        raise ValueError("message required; require 0 <= modulation_index <= 1 and sample_rate > carrier")
    if not all(isfinite(value) and -1 <= value <= 1 for value in message):
        raise ValueError("message samples must be finite and normalized to [-1, 1]")
    return [(1 + modulation_index * value) * cos(2*pi*carrier_hz*n/sample_rate_hz)
            for n, value in enumerate(message)]

def envelope(samples: list[float], window: int) -> list[float]:
    if window < 1:
        raise ValueError("window must be positive")
    rectified = [abs(x) for x in samples]
    return [sum(rectified[max(0, i-window+1):i+1]) / len(rectified[max(0, i-window+1):i+1]) for i in range(len(samples))]
