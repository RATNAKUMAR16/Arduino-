# Microcontroller Fundamentals

## Project Description
Model a digital output pin with explicit mode and level state.

## Objective
Practice the distinction between configuring a pin and setting its output in a small software model.

## Technologies Used
Python 3.10+, standard library.

## Requirements
Python 3.10+; no board or package required.

## Working Principle
A pin configured as output may be set to low or high. Reads return the modeled level; electrical behavior is not simulated.

## Implementation
The `DigitalPin` class rejects writes before output mode and rejects non-binary levels.

## Execution Instructions
Run `python examples/demo.py`; run `python tests/test_pin.py` for tests.

## Circuit Diagram
Not applicable: no physical pin or wiring is used. Connect actual hardware only using the board manufacturer's electrical limits and documentation.

## Results and Output
The example configures an output, writes high, and prints `1`; this is software state only.

## Applications
Learning GPIO APIs and writing unit tests before target-board integration.

## Future Improvements
Add input pull modes, board-specific adapters, and hardware-in-the-loop tests when a board is available.
