from cmath import exp, phase
from math import pi

def modulate(message: list[float], carrier_hz: float, deviation_hz: float,
             sample_rate_hz: float) -> list[complex]:
    if not message or carrier_hz <= 0 or deviation_hz < 0 or sample_rate_hz <= 0:
        raise ValueError("message required; carrier and sample rate positive; deviation non-negative")
    if carrier_hz + deviation_hz * max(abs(x) for x in message) >= sample_rate_hz / 2:
        raise ValueError("maximum instantaneous frequency must be below Nyquist")
    phase_value = 0.0
    result = []
    for value in message:
        phase_value += 2*pi*(carrier_hz + deviation_hz*value)/sample_rate_hz
        result.append(exp(1j*phase_value))
    return result

def demodulate(samples: list[complex], carrier_hz: float, sample_rate_hz: float,
               deviation_hz: float) -> list[float]:
    if len(samples) < 2 or carrier_hz < 0 or sample_rate_hz <= 0 or deviation_hz <= 0:
        raise ValueError("at least two samples, non-negative carrier, and positive rate/deviation required")
    estimates = []
    for previous, current in zip(samples, samples[1:]):
        phase_step = phase(current * previous.conjugate())
        frequency = phase_step * sample_rate_hz / (2*pi)
        estimates.append((frequency - carrier_hz) / deviation_hz)
    return estimates
