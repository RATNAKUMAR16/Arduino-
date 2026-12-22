# Temperature Monitoring System

## Project Description
Convert a supplied voltage reading to a temperature using an explicitly selected linear sensor scale, then classify it against limits.

## Objective
Separate sensor conversion assumptions from threshold logic.

## Technologies Used
Python 3.10+, standard library.

## Requirements
Python 3.10+; input voltage must be supplied by a user or data source.

## Working Principle
For the stated illustrative scale of 10 mV/°C and zero offset, `temperature_C = voltage_mV / 10`. The scale is a configurable assumption, not a sensor datasheet claim.

## Implementation
The module converts non-negative millivolts and classifies below/within/above a configured range.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_temperature.py` for tests.

## Circuit Diagram
No hardware circuit is included. For a real sensor, follow its datasheet and validate the ADC reference, wiring, and calibration.

## Results and Output
The demo uses a declared 250 mV example and prints its calculated temperature and range label; it is not a measurement.

## Applications
Temperature-monitoring logic prototypes and unit-test exercises.

## Future Improvements
Read calibrated CSV data, record uncertainty, and add a board-specific ADC acquisition layer.
