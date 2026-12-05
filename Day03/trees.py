class Trees:

    TREE = "#"

    def __init__(self, data: list[str]):
        self.data = data
        if not data:
            raise ValueError("Data is invalid - it's empty")
        self.size = len(data[0])
        if self.size == 0:
            raise ValueError("First line is empty")
        if len(data) != self.size:
            raise ValueError("Data is invalid - it's not a square. There are {} rows and {} columns".format(len(data), self.size))
        if any([d for d in data if len(d) != self.size]):
            raise ValueError("Data is invalid - there are rows with different lengths")

    def count_squares(self) -> int:
        count = 0
        for row in range(self.size-1):
            for col in range(self.size-1):
                if self.data[row][col] == self.TREE:
                    space = self.size - max(row, col)
                    for i in range(1, space):
                        if self.data[row][col + i] == self.TREE and self.data[row + i][col] == self.TREE and self.data[row + i][col + i] == self.TREE:
                            count += 1
        return count