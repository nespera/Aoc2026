from abc import ABC
from math import floor


class Microwave:
    def __init__(self, initial_value: int = 0):
        self.display = initial_value

    def apply(self, operation: Operation) -> Microwave:
        value_before = self.display
        operation.apply(self)
        if self.display > 9999:
            self.display = value_before
        return self

    @staticmethod
    def traverse(instructions: list[Operation], numbers_seen: set[int], depth: int, max_depth: int, current_value: int):
        if depth >= max_depth:
            return
        next_steps: set[int] = set()
        for instruction in instructions:
            microwave = Microwave(current_value)
            microwave.apply(instruction)
            if microwave.display not in numbers_seen:
                next_steps.add(microwave.display)
                numbers_seen.add(microwave.display)
        for n in next_steps:
            Microwave.traverse(instructions, numbers_seen, depth + 1, max_depth, n)

    @staticmethod
    def traverse_no_recurse(instructions: list[Operation], numbers_seen: set[int], next_values: set[int]):
        while next_values:
            new_next_values = set()
            for n in next_values:
                for instruction in instructions:
                    microwave = Microwave(n)
                    microwave.apply(instruction)
                    if microwave.display not in numbers_seen:
                        new_next_values.add(microwave.display)
                        numbers_seen.add(microwave.display)
            next_values = new_next_values

class Operation(ABC):
    def apply(self, microwave: Microwave) -> Microwave:
        pass

class SimpleNumber(Operation):
    def __init__(self, number: int):
        self.number = number

    def apply(self, microwave) -> Microwave:
        if microwave.display == 0:
            microwave.display = self.number
        else:
            microwave.display = int(str(microwave.display) + str(self.number))
        return microwave

class Star(Operation):
    def __init__(self, number: int):
        self.number = number

    def apply(self, microwave) -> Microwave:
        microwave.display = self.number * microwave.display
        return microwave

class Slash(Operation):
    def __init__(self, number: int):
        self.number = number
        if number == 0:
            raise ValueError("Cannot divide by zero")

    def apply(self, microwave) -> Microwave:
        microwave.display = floor(microwave.display / self.number)
        return microwave

class Replace(Operation):
    def __init__(self, source: int, target: int):
        self.source = source
        self.target = target

    def apply(self, microwave) -> Microwave:
        microwave.display = int(str(microwave.display).replace(str(self.source), str(self.target)))
        return microwave

class Octal(Operation):
    def apply(self, microwave) -> Microwave:
        microwave.display = int(oct(microwave.display).replace("0o", ""))
        return microwave

class Backspace(Operation):
    def apply(self, microwave) -> Microwave:
        if microwave.display < 10:
            microwave.display = 0
        else:
            microwave.display = int(str(microwave.display)[:-1])
        return microwave