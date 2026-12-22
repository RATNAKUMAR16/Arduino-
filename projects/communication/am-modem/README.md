# AM Modulation and Demodulation

## Project Description
Generate an amplitude-modulated real carrier and estimate its envelope with a moving average.

## Objective
Explore carrier, message, modulation index, and a simple envelope detector.

## Technologies Used
Python 3.10+, `math`, standard library.

## Requirements
Python 3.10+; sample rate must exceed carrier frequency.

## Working Principle
`x(t)=(1+μm(t))cos(2πfct)` for a normalized message. The detector averages absolute-value samples across a short carrier window; this is a teaching approximation, not a complete receiver.

## Implementation
The module returns time-domain samples and a moving-average envelope estimate.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_am.py`.

## Circuit Diagram
Not applicable: this is a numerical baseband simulation, not an RF circuit.

## Results and Output
The demo reports sample count and peak amplitude for fixed parameters. These are computed samples, not transmitted or measured RF.

## Applications
AM fundamentals, modulation-index exercises, and receiver limitations.

## Future Improvements
Add noise, carrier-frequency offset, and a better low-pass filter with measured error metrics.
