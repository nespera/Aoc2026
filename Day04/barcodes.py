import re
import itertools
from itertools import batched


class Barcode:
    def __init__(self, data: str):
        self.data = data
        if not re.match("^[roygbv?]+$", self.data):
            raise ValueError("Barcode data must only contain characters from the set {r, o, y, g, b, v, ?}")

    def can_split(self, chunk_size: int) -> bool:
        data_to_split = self.data
        while len(data_to_split) % chunk_size != 0:
            data_to_split += "?"
        chunks: list[str] = ["".join(x) for x in batched(data_to_split, chunk_size)]
        accumulator = list("?" * chunk_size)
        for chunk in chunks:
            for i in range(chunk_size):
                if chunk[i] != "?":
                    if accumulator[i] == "?":
                        accumulator[i] = chunk[i]
                    elif accumulator[i] != chunk[i]:
                        return False
        return True

    def instructions(self) -> int:
        for chunk_size in range(1, len(self.data)):
            if self.can_split(chunk_size):
                return chunk_size
        return len(self.data)