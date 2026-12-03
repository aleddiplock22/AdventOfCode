from abc import ABC, abstractmethod
from pathlib import Path

from colorama import Fore

INPUTS_DIR = Path("./solvers/inputs")


class Solver(ABC):
    def __init__(self, day: int):
        self.day = day
        self.test: bool = False
        self._formatted_input = None

    @property
    @abstractmethod
    def formatted_input():
        raise NotImplementedError

    @abstractmethod
    def part_1(self, test: bool = False) -> str:
        return "-"

    @abstractmethod
    def part_2(self, test: bool = False) -> str:
        return "-"

    def solve(self) -> None:
        print(
            Fore.GREEN,
            "--- Advent Of Code 2026 ---",
            Fore.RESET,
            Fore.RED,
            f"\n[Part 1] Test: {self.part_1(test=True)}, Main: {self.part_1()}",
            f"\n[Part 2] Test: {self.part_2(test=True)}, Main: {self.part_2()}",
        )

    @property
    def _input_path(self) -> Path:
        return INPUTS_DIR.joinpath(f"{self.day:02}/{'test' if self.test else 'main'}.txt")

    ### Helpers
    def load_problem_lines(self) -> list[str]:
        with self._input_path.open("r") as f:
            return [line.strip() for line in f.readlines()]

    def load_grid(self) -> list[str]:
        with self._input_path.open("r") as f:
            return [[*line.strip()] for line in f.readlines()]

    def print_grid(self, grid: list[list[str]]) -> None:
        for _r, row in enumerate(grid):
            print(row)
