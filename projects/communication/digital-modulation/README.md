# Digital Modulation Simulation

## Project Description
Map binary data to BPSK or Gray-coded QPSK complex symbols and make hard-decision symbol estimates.

## Objective
Practice constellation mapping and slicing without a channel or physical transmitter.

## Technologies Used
Python 3.10+, standard library.

## Requirements
Python 3.10+; QPSK input must contain an even number of bits.

## Working Principle
BPSK maps 0 to +1 and 1 to -1. QPSK maps bit pairs to four unit-energy points in the complex plane. The receiver makes nearest-quadrant decisions.

## Implementation
The module validates bits, supports both mappings, and returns decoded bit strings.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_modulation.py`.

## Circuit Diagram
Not applicable: symbols are complex numbers in software; there is no RF or modem circuit.

## Results and Output
The demo prints symbol lists and recovers its input bits in an ideal, noiseless model. This does not claim performance over a real channel.

## Applications
Constellation-diagram exercises, digital communication fundamentals, and future BER simulation.

## Future Improvements
Add seeded noise, soft decisions, and bit-error-rate tests over declared SNR points.
