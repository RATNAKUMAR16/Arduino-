from math import isfinite

def evaluate(readings: dict[str, float], limits: dict[str, tuple[float, float]]) -> list[str]:
    alerts = []
    for name, value in readings.items():
        if name not in limits:
            raise ValueError(f"missing limits for {name}")
        low, high = limits[name]
        if not all(isfinite(item) for item in (value, low, high)) or low >= high:
            raise ValueError(f"invalid readings or limits for {name}")
        if value < low:
            alerts.append(f"{name}: below range")
        elif value > high:
            alerts.append(f"{name}: above range")
    return alerts
