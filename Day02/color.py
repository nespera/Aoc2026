class Robot:

    COLORS: str = "roygbv"

    def __init__(self):
        self.color = "r"
        self.distance = 0

    def step(self, new_color: str) -> None:
        if new_color not in self.COLORS:
            raise ValueError("Invalid color")
        now = self.COLORS.index(self.color)
        new = self.COLORS.index(new_color)
        steps = new - now
        if steps <= 0:
            steps += len(self.COLORS)
        self.distance += steps
        self.color = new_color

    def steps(self, colors: str) -> None:
        for color in colors:
            self.step(color)