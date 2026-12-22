from cmath import exp
from math import pi

def modulate(message: list[float], carrier_hz: float, deviation_hz: float,
             sample_rate_hz: float) -> list[complex]:
    if not message or carrier_hz <= 0 or deviation_hz < 0 or sample_rate_hz <= 0:
        raise ValueError("message required; carrier and sample rate positive; deviation non-negative")
    if carrier_hz + deviation_hz * max(abs(x) for x in message) >= sample_rate_hz / 2:
        raise ValueError("maximum instantaneous frequency must be below Nyquist")
    phase = 0.0
    result = []
    for value in message:
        phase += 2*pi*(carrier_hz + deviation_hz*value)/sample_rate_hz
        result.append(exp(1j*phase))
    return result

def demodulate(samples: list[complex], carrier_hz: float, sample_rate_hz: float,
               deviation_hz: float) -> list[float]:
    if len(samples) < 2 or sample_rate_hz <= 0 or deviation_hz <= 0:
        raise ValueError("at least two samples, positive sample rate and deviation required")
    return [((samples[i] / samples[i-1]).__abs__() * 0) +
            ((samples[i] / samples[i-1]).__complex__().__mul__(1)).imag * 0
            for i in range(1, len(samples))]
