class Board():
    def __init__(self, row: int, col: int, cell_size: int):
        self.width, self.height = col * cell_size, row * cell_size
        self.grid = [[ 0 for _ in range(col)] for _ in range(row)]
        self.cell_size = cell_size

    def change_cell_status(self, id: int, pos: tuple[int, int]):
        x, y = pos
        self.grid[y][x] = id

    def get_cell_hb(self, pos: tuple[int, int]):
        x, y= pos
        return (x * self.cell_size, y * self.cell_size, self.cell_size, self.cell_size)