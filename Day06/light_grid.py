import re
from dataclasses import dataclass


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


@dataclass
class Node:
    value: int
    connections: set[int]

    def __init__(self, value: int, connections: set[int] | None = None):
        self.value = value
        self.connections = connections or set()

    def __hash__(self) -> int:
        return hash(self.value)

class Grid:
    def __init__(self, nodes: dict[int, Node] | None = None):
        self.nodes: dict[int, Node] = nodes or {}

    def build(self, instructions: list[InstructionLine]):
        for instruction in instructions:
            for source_id, target_id in instruction.parse():
                self._ensure_node(source_id).connections.add(target_id)
                self._ensure_node(target_id).connections.add(source_id)

    def central_node(self) -> int:
        temp = Grid(dict(self.nodes))
        temp.nodes.clear()
        return 0

    def _ensure_node(self, source: int) -> Node:
        if source not in self.nodes:
            self.nodes[source] = Node(source)
        return self.nodes[source]