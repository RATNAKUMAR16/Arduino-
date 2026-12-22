def monitor(readings: list[float], low: float, high: float) -> list[bool]:
    if low >= high:
        raise ValueError("low threshold must be less than high threshold")
    alarm = False
    states = []
    for value in readings:
        if value >= high:
            alarm = True
        elif value <= low:
            alarm = False
        states.append(alarm)
    return states
