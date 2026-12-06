from abc import ABC
from math import floor


class Microwave:
    def __init__(self, initial_value: int = 0):
        self.display = initial_value

    def apply(self, operation: Operation) -> Microwave:
        return operation.apply(self)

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