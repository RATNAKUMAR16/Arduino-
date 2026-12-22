def celsius_from_millivolts(voltage_mv: float, millivolts_per_celsius: float = 10.0,
                             offset_celsius: float = 0.0) -> float:
    if voltage_mv < 0 or millivolts_per_celsius <= 0:
        raise ValueError("voltage must be non-negative and scale must be positive")
    return voltage_mv / millivolts_per_celsius + offset_celsius

def classify(value: float, minimum: float, maximum: float) -> str:
    if minimum >= maximum:
        raise ValueError("minimum must be less than maximum")
    return "below" if value < minimum else "above" if value > maximum else "within"
