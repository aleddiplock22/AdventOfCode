from .solver import Solver


class Day02(Solver):
    COLOUR_POSITIONS = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    def __init__(self):
        super().__init__(day=2)

    @property
    def formatted_input(self) -> str:
        return self.load_problem_lines()[0]

    def _dist(self, position: int, target_position: int) -> int:
        N = len(self.COLOUR_POSITIONS)
        return N if position == target_position else (target_position - position) % N

    def part_1(self, test: bool = False):
        self.test = test

        colour_program = self.formatted_input
        position = 0
        total_distance = 0
        for next_colour_target in colour_program:
            target_position = self.COLOUR_POSITIONS[next_colour_target]

            distance = self._dist(position, target_position)
            total_distance += distance

            position = target_position

        return total_distance

    def part_2(self, test: bool = False):
        """
        distancemaxxing
        """
        self.test = test

        colour_program = [*self.formatted_input]

        position = 0
        optimal_next_position = 0

        reversed_colour_map = {pos: col for col, pos in self.COLOUR_POSITIONS.items()}

        distance = 0
        while len(colour_program) > 0:
            if reversed_colour_map[optimal_next_position] in colour_program:
                distance += self._dist(position, optimal_next_position)
                colour_program.remove(reversed_colour_map[optimal_next_position])
                position = optimal_next_position
                optimal_next_position = 0
            else:
                optimal_next_position = (optimal_next_position - 1) % len(self.COLOUR_POSITIONS)

        return distance


if __name__ == "__main__":
    Day02().solve()
