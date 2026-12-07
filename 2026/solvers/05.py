from functools import lru_cache
from itertools import combinations_with_replacement, permutations

from .solver import Solver


class Day05(Solver):
    def __init__(self):
        super().__init__(day=5)

    @property
    def formatted_input(self):
        return [instruction[1:-1] for instruction in self.load_problem_lines()[0].split(" ")]

    @lru_cache
    def apply_instruction(self, value: int, instruction: str) -> int:
        if "*" in instruction:
            return value * int(instruction[1:])

        if "/" in instruction:
            return value // int(instruction[1:])

        if "->" in instruction:
            a, b = instruction.split("->")
            return int(str(value).replace(a, b))

        if "oct" in instruction:
            return int(oct(value).removeprefix("0o"))

        if "bksp" in instruction:
            backspaced = str(value)[:-1]
            if not backspaced:
                return 0
            return int(backspaced)

        return int(str(value) + str(instruction))

    def part_1(self, test: bool = False):
        self.test = test

        instructions = self.formatted_input
        unique_numbers = set()
        for r in range(1, 4):
            for instruction_set_combo in combinations_with_replacement(instructions, r=r):
                for instruction_set in permutations(instruction_set_combo):
                    value = 0
                    for instruction in instruction_set:
                        value = self.apply_instruction(value, instruction)
                    unique_numbers.add(value)

        return sum(unique_numbers)

    def part_2(self, test: bool = False):
        """
        ANY NUMBER OF BUTTON PRESSES

        -> Cannot brute force this bit! At least need a smarter cache hmm
        """
        self.test = test

        instructions = self.formatted_input

        unique_sum = 0
        all_starting_values = {0}
        new_starting_values = all_starting_values.copy()

        while True:
            next_starting_values = set()
            for instruction in instructions:
                for starting_value in new_starting_values:
                    new_value = self.apply_instruction(starting_value, instruction)
                    if len(str(new_value)) > 4:
                        continue
                    if new_value not in all_starting_values:
                        all_starting_values.add(new_value)
                        next_starting_values.add(new_value)
                        unique_sum += new_value

            if not len(new_starting_values) > 0:
                break

            new_starting_values = next_starting_values.copy()

        return unique_sum


if __name__ == "__main__":
    Day05().solve()
