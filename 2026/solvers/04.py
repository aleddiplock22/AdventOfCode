from .solver import Solver


class Day04(Solver):
    ALLOWED_LETTERS = {"r", "o", "y", "g", "b", "v"}

    def __init__(self):
        super().__init__(day=4)

    @property
    def formatted_input(self):
        return self.load_problem_lines()

    def find_shortest_repeating_substring_length(self, string: str) -> int:
        unique_str = set(string)
        if unique_str == {"?"} or (len(unique_str) == 2 and "?" in unique_str):
            return 1
        pattern = ""

        for idx, char in enumerate(string):
            if idx == 0 and char != "?":
                pattern += char
                continue

            if char == "?":
                best = 1e9
                letters_intersection = self.ALLOWED_LETTERS.intersection(set(string))
                if "?" in letters_intersection:
                    letters_intersection.remove("?")
                for wildcard_letter in letters_intersection:
                    _string = [*string]
                    _string[idx] = wildcard_letter
                    _string = "".join(_string)
                    best = min(best, self.find_shortest_repeating_substring_length(_string))
                return best

            if char == pattern[idx % len(pattern)]:
                continue
            else:
                pattern = string[: idx + 1]

        return len(pattern)

    def part_1(self, test: bool = False):
        self.test = test

        total = 0
        for string in self.formatted_input:
            ans = self.find_shortest_repeating_substring_length(string)
            print(f"{string=} {ans=}")
            total += ans

        return total

    def part_2(self, test: bool = False):
        self.test = test
        return super().part_2(test)


if __name__ == "__main__":
    Day04().solve()
