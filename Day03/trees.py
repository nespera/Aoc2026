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

    def has_tree(self, row: int, col: int):
        if row < 0 or col < 0 or row >= self.size or col >= self.size:
            return False
        return self.data[row][col] == self.TREE

    def count_squares(self) -> int:
        result = 0
        for row in range(self.size-1):
            for col in range(self.size-1):
                if self.has_tree(row,col):
                    space = self.size - max(row, col)
                    for i in range(1, space):
                        if self.has_tree(row,col + i) and self.has_tree(row + i,col) and self.has_tree(row + i, col + i):
                            result += 1
        return result

    def count_rot_squares(self) -> int:
        result = 0
        for row in range(self.size-1):
            for col in range(self.size-1):
                if self.has_tree(row, col):
                    vspace = self.size - row
                    hspace = self.size - col
                    for row_offset in range(0, vspace):
                        for col_offset in range(1, hspace):
                            if (self.has_tree(row + row_offset, col + col_offset) and
                                    self.has_tree(row + row_offset + col_offset, col + col_offset - row_offset) and
                                    self.has_tree(row + col_offset, col - row_offset)):
                                result += 1
        return result