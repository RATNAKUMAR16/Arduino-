# Sensor Monitoring System

## Project Description
Process a stream of numeric sensor readings and report threshold alarms using an explicit hysteresis band.

## Objective
Avoid alarm chatter near a threshold while keeping the rule simple and testable.

## Technologies Used
Python 3.10+, standard library.

## Requirements
Python 3.10+; readings must be supplied by the caller.

## Working Principle
Alarm turns on at or above `high` and turns off at or below `low`; between them, the prior state is retained.

## Implementation
`monitor` validates `low < high` and returns one alarm state per input sample.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_monitor.py` for checks.

## Circuit Diagram
Not applicable: this repository processes provided values and does not connect to a sensor.

## Results and Output
The demo prints alarm state transitions for its literal example values. They are demonstration inputs, not recorded measurements.

## Applications
Sensor-dashboard logic and embedded alarm-state exercises.

## Future Improvements
Add timestamped CSV ingestion, missing-sample policy, and a hardware-specific acquisition adapter.
