# Embedded Systems and Communication Simulations

Portable, testable educational simulations for embedded-system concepts and basic communication schemes. No physical hardware test or RF transmission is claimed.

## Projects
### Embedded systems
- [Microcontroller Fundamentals](projects/embedded/microcontroller-fundamentals/README.md)
- [Sensor Monitoring System](projects/embedded/sensor-monitor/README.md)
- [Temperature Monitoring System](projects/embedded/temperature-monitor/README.md)
### Communication systems
- [AM Modulation and Demodulation](projects/communication/am-modem/README.md)
- [FM Modulation and Demodulation](projects/communication/fm-modem/README.md)
- [Digital Modulation Simulation](projects/communication/digital-modulation/README.md)

## Run and test
Python 3.10+ and the standard library are sufficient. Each folder has a runnable example. Run tests from the root with `find projects -name 'test_*.py' -print0 | xargs -0 -n1 python`.
