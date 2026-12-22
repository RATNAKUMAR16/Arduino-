# FM Modulation and Demodulation

## Project Description
Create and demodulate a complex-baseband FM sequence for a normalized message.

## Objective
Connect message amplitude to instantaneous phase increment and frequency deviation.

## Technologies Used
Python 3.10+, `cmath`, standard library.

## Requirements
Python 3.10+; message samples are assumed to be equally spaced.

## Working Principle
The phase increment is `2π(fc + kf*m[n])/fs`. The complex exponential preserves phase without real-signal phase-unwrapping ambiguity. Demodulation uses adjacent phase differences.

## Implementation
The functions validate rates and parameters, integrate phase, and estimate instantaneous frequency from complex samples.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_fm.py`.

## Circuit Diagram
Not applicable: this is a complex-baseband mathematical simulation, not an RF transmitter/receiver circuit.

## Results and Output
The demo prints one estimate per adjacent sample pair. The first message sample is not recovered because no prior phase sample is provided. These are ideal software calculations, not RF measurements.

## Applications
Studying phase accumulation, frequency deviation, and demodulation assumptions.

## Future Improvements
Add a known phase reference, noise, carrier recovery, and a normalized error analysis against known message samples.
