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
            f"\nPart 1: Test={self.part_1(test=True)}, Main={self.part_1()}",
            f"\nPart 2: Test={self.part_2(test=True)}, Main={self.part_2()}",
        )

    ### Helpers

    @staticmethod
    def load_problem_lines(day: int, test: bool = False) -> list[str]:
        with INPUTS_DIR.joinpath(f"{day:02}/{'test' if test else 'main'}.txt").open("r") as f:
            return [line.strip() for line in f.readlines()]
