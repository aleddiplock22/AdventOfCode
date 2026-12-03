from .solver import Solver


class Day03(Solver):
    TREE = "#"

    def __init__(self):
        super().__init__(day=3)
        self.found = set()

    @property
    def formatted_input(self):
        return self.load_grid()

    def _num_squares(self, r: int, c: int, grid: list[list[str]]) -> int:
        R = len(grid)
        C = len(grid[0])

        if grid[r][c] != self.TREE:
            return 0

        squares_found = 0
        for r1 in range(r + 1, R):
            if grid[r1][c] == self.TREE:
                # found top right corner
                c1 = c + (r1 - r)
                if (
                    # in grid
                    c1 < C
                    and
                    # bottom left
                    grid[r][c1] == self.TREE
                    and
                    # bottom right
                    grid[r1][c1] == self.TREE
                ):
                    squares_found += 1

        return squares_found

    def _num_squares_with_rotation(self, r: int, c: int, grid: list[list[str]]) -> int:
        R = len(grid)
        C = len(grid[0])

        if grid[r][c] != self.TREE:
            return 0

        squares_found = 0
        for dr in range(0, R):
            for dc in range(0, C):
                if dr == 0 and dc == 0:
                    continue

                # switched around these to feel like (x,y) coords from
                # the top left for my brain to work... the classic aoc grid self-inflicted confusion :)
                c_top_right, r_top_right = c + dc, r + dr
                c_bottom_right, r_bottom_right = c + (dc - dr), r + (dc + dr)
                c_bottom_left, r_bottom_left = c + (-dr), r + dc

                # check in bounds
                if not (
                    (0 <= r_top_right < R)
                    and (0 <= r_bottom_right < R)
                    and (0 <= r_bottom_left < R)
                    and (0 <= c_top_right < C)
                    and (0 <= c_bottom_right < C)
                    and (0 <= c_bottom_left < C)
                ):
                    continue

                if (
                    grid[r_top_right][c_top_right] == self.TREE
                    and grid[r_bottom_right][c_bottom_right] == self.TREE
                    and grid[r_bottom_left][c_bottom_left] == self.TREE
                ):
                    all_coords = tuple(
                        sorted(
                            [
                                (c, r),
                                (c_top_right, r_top_right),
                                (c_bottom_right, r_bottom_right),
                                (c_bottom_left, r_bottom_left),
                            ]
                        )
                    )
                    if all_coords not in self.found:
                        self.found.add(all_coords)
                        squares_found += 1

        return squares_found

    def part_1(self, test: bool = False):
        """
        Finding squares in a grid

        square defined as four equidistant 'corners'.
        """
        self.test = test

        grid = self.formatted_input  # grid[y][x]
        total_squares = 0
        for r, row in enumerate(grid):
            for c in range(len(row)):
                total_squares += self._num_squares(r, c, grid)

        return total_squares

    def part_2(self, test: bool = False):
        """
        Notes:

            - would've been good to think of this one as complex numbers rotating 90 deg kind of thing
            so (x + iy), (x - iy), (-x - iy), (-x + iy) or something like that idk!
            - also being more efficient to avoid having to sift out duplicates... oh well :)

        """
        self.test = test

        grid = self.formatted_input  # grid[y][x]
        total_squares = 0
        for r, row in enumerate(grid):
            for c in range(len(row)):
                total_squares += self._num_squares_with_rotation(r, c, grid)

        return total_squares


if __name__ == "__main__":
    Day03().solve()
