from collections import defaultdict
from math import prod

from .solver import Solver


class Day01(Solver):
    def __init__(self):
        super().__init__(day=1)

    @property
    def formatted_input(self) -> list[str]:
        return list(map(int, self.load_problem_lines(1, self.test)))

    def counted_containers(self) -> list[tuple]:
        counter = defaultdict(int)
        for container_id in self.formatted_input:
            counter[container_id] += 1
        return [tuple(counted) for counted in counter.items()]

    def top_three_containers(self, reverse: bool = True) -> list[str]:
        return sorted(self.counted_containers(), key=lambda x: x[1], reverse=reverse)[:3]

    def part_1(self, test: bool = False) -> str:
        self.test = test
        return str(prod(int(container_id) for container_id, _count in self.top_three_containers()))

    def part_2(self, test: bool = False) -> str:
        self.test = test
        return str(
            prod(
                int(container_id)
                for container_id, _count in self.top_three_containers(reverse=False)
            )
        )


if __name__ == "__main__":
    Day01().solve()
