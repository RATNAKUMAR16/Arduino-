class DigitalPin:
    def __init__(self):
        self.mode = "input"
        self.level = 0

    def configure_output(self) -> None:
        self.mode = "output"

    def write(self, level: int) -> None:
        if self.mode != "output":
            raise RuntimeError("configure output mode before writing")
        if level not in (0, 1):
            raise ValueError("digital level must be 0 or 1")
        self.level = level

    def read(self) -> int:
        return self.level
