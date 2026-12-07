from collections import defaultdict, deque
from itertools import combinations

import numpy as np

from .solver import Solver


class Day06(Solver):
    def __init__(self):
        super().__init__(day=6)

    @property
    def formatted_input(self) -> tuple[int, list[int]]:
        lines = self.load_problem_lines()

        return [
            (int(light), tuple(map(int, connections.split(","))))
            for line in lines
            for light, connections in (line.split("-"),)
        ]

    def find_distance(self, i: int, j: int, grid_connections: dict[int, int]) -> int:
        if i == j:
            return 0
        if j in grid_connections[i]:
            return 1

        positions = deque(((0, i),))

        seen = set()
        while positions:
            curr_dist, curr_pos = positions.popleft()
            if curr_pos == j:
                return curr_dist

            for next_pos in grid_connections[curr_pos]:
                if next_pos in seen:
                    continue
                seen.add(next_pos)
                positions.append((curr_dist + 1, next_pos))

        raise AssertionError(f"Couldn't find distance from {i=} to {j=} in {grid_connections=}")

    def part_1(self, test: bool = False):
        self.test = test

        grid_connections = defaultdict(list)

        # graph = nx.Graph()
        for light, connections in self.formatted_input:
            for connection in connections:
                # graph.add_edge(light, connection)
                grid_connections[light].append(connection)
                grid_connections[connection].append(light)

        largest = max(grid_connections.keys())

        """
        Sadly a bit slow to find a full distances matrix, so just doing corners,
        using the properties of the problem i suppose!

        but answer could've have been the node with the lowest 'eccentricity' i.e.
        the average distance to all other nodes. which is pretty cool!
        """

        grid_connections_list = sorted(
            grid_connections.items(), key=lambda x: len(x[1]), reverse=False
        )
        corners = grid_connections_list[:4]

        for i in range(1, largest):
            distance_to_corners = {
                self.find_distance(i, corner, grid_connections) for corner, _ in corners
            }
            if len(distance_to_corners) == 1:
                return i

        raise RuntimeError("oops")

    def part_2(self, test: bool = False):
        """
        Ah I'm not a million miles off with this diamonds being drawn around known points with 'radius= distance to target point'
        but I just don't want to figure out getting the grid orientation right etc.
        and then figuring out positions from corners, something like:


        ```
        def position_from_corners(
            self,
            light: int,
            bottom_left: int,
            bottom_right: int,
            grid_width: int,
            grid_connections,
        ):
            distance_from_bottom_left = self.find_distance(bottom_left, light, grid_connections)
            distance_from_bottom_right = self.find_distance(bottom_right, light, grid_connections)
            x = (distance_from_bottom_left - distance_from_bottom_right + grid_width) // 2
            y = (distance_from_bottom_left + distance_from_bottom_right - grid_width) // 2
            return x, y
        ```

        """
        self.test = test

        grid_connections = defaultdict(list)

        for light, connections in self.formatted_input:
            for connection in connections:
                grid_connections[light].append(connection)
                grid_connections[connection].append(light)

        grid_connections_list = sorted(
            grid_connections.items(), key=lambda x: len(x[1]), reverse=False
        )
        corners = [c[0] for c in grid_connections_list[:4]]

        corner_distances = []
        done = set()
        for corner in corners:
            for other_corner in corners:
                if corner == other_corner:
                    continue

                hashed = str(max(corner, other_corner)) + "," + str(min(corner, other_corner))
                if hashed in done:
                    continue
                done.add(hashed)

                distance = self.find_distance(corner, other_corner, grid_connections)
                corner_distances.append(((corner, other_corner), distance))
        sorted_corner_comparisons = sorted(corner_distances, key=lambda x: x[1], reverse=True)
        opposites = [x[0] for x in sorted_corner_comparisons[:2]]
        grid_width = sorted_corner_comparisons[-1][1]
        orientations_to_check = []
        for first_diagonal, second_diagonal in [
            (opposites[0], opposites[1]),
            (opposites[1], opposites[0]),
        ]:
            for top_left, bottom_right in [first_diagonal, first_diagonal[::-1]]:
                for top_right, bottom_left in [second_diagonal, second_diagonal[::-1]]:
                    orientations_to_check.append((top_left, top_right, bottom_left, bottom_right))
        print(opposites)

        cartesian_grid: dict[int, tuple[int, int]] = {}
        target: int = 0
        if self.test:
            cartesian_grid = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
            target = 7
        else:
            cartesian_grid = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
            target = 2026

        distances: list[tuple[tuple[int, int], int]] = []
        rectangles: list[tuple[int, int, int, int]] = []
        for i in range(1, 4):
            distance = self.find_distance(i, target, grid_connections)
            distances.append(((i, target), distance))
            centre_x, centre_y = cartesian_grid[i]

            # (x, y) for each corner
            rectangles.append(
                (
                    (centre_x, centre_y + distance),
                    (centre_x + distance, centre_y),
                    (centre_x, centre_y - distance),
                    (centre_x - distance, centre_y),
                )
            )

        import matplotlib.pyplot as plt
        from matplotlib.patches import Polygon

        axes = plt.gca()
        for trlb, colour in zip(rectangles, ["red", "green", "pink"], strict=True):
            axes.add_patch(
                Polygon(
                    trlb,  # (T=(x,y), R, L, B)
                    fill=False,
                    edgecolor=colour,
                    linewidth=2,
                )
            )

        plt.axis("equal")
        plt.grid(True)
        plt.show()

        return -1


if __name__ == "__main__":
    Day06().solve()
