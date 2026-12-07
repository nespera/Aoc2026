import re


class InstructionLine:
    def __init__(self, instruction: str):
        self.instruction = instruction

    def parse(self) -> set[tuple[int, int]]:
        match = re.match(r'^(\d+)-(\d.*)', self.instruction.strip())
        if match is None or match.group(1) is None or match.group(2) is None:
            raise ValueError(f"Invalid instruction format: `{self.instruction}`")
        source = int(match.group(1))
        targets = match.group(2).split(",")
        return {(source, int(target)) for target in targets}