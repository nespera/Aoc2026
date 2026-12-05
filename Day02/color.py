class Robot:

    COLORS: str = "roygbv"

    def __init__(self):
        self.color = "r"
        self.distance = 0

    def step(self, new_color: str) -> None:
        if new_color not in self.COLORS:
            raise ValueError("Invalid color")
        steps = self.distance_between(new_color, self.color)
        self.distance += steps
        self.color = new_color

    @staticmethod
    def distance_between(new_color: str, old_color: str) -> int:
        now = Robot.COLORS.index(old_color)
        new = Robot.COLORS.index(new_color)
        steps = new - now
        if steps <= 0:
            steps += len(Robot.COLORS)
        return steps

    @staticmethod
    def maximize(input_prog: str) -> str:
        output_prog = ""
        current = "r"
        while input_prog:
            max_index = 0
            max_found = 0
            for i, c in enumerate(input_prog):
                if Robot.distance_between(c, current) > max_found:
                    max_found = Robot.distance_between(c, current)
                    max_index = i
            output_prog += input_prog[max_index]
            current = input_prog[max_index]
            input_prog = input_prog[:max_index] + input_prog[max_index + 1:]
        return output_prog

    def steps(self, colors: str) -> None:
        for color in colors:
            self.step(color)