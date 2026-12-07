import re
from copy import deepcopy
from dataclasses import dataclass
from sys import remote_exec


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

    def _remove(self, target: int):
        if target in self.nodes:
            del self.nodes[target]
        for node in self.nodes:
            if target in self.nodes[node].connections:
                self.nodes[node].connections.remove(target)

    def _connection_count(self) -> dict[int, int]:
        return {node.value : len(node.connections) for node in self.nodes.values()}

    def central_node(self) -> int:
        temp = Grid(deepcopy(self.nodes))
        while len(temp.nodes) > 1:
            connection_count = temp._connection_count()
            minimum_connections = min(connection_count.values())
            for cc in connection_count.keys():
                if connection_count[cc] == minimum_connections:
                    temp._remove(cc)
        return list(temp.nodes.keys())[0]

    def _ensure_node(self, source: int) -> Node:
        if source not in self.nodes:
            self.nodes[source] = Node(source)
        return self.nodes[source]