import argparse
import importlib
import sys
from pathlib import Path

from colorama import Fore


def solve(day: int) -> None:
    solvers = importlib.import_module(f"solvers.{day:02}")
    solver = getattr(solvers, f"Day{day:02}")()
    solver.solve()


def init(day: int) -> None:
    solvers_base_dir = Path("./solvers")
    solve_file = solvers_base_dir.joinpath(f"{day:02}.py")
    if solve_file.exists():
        sys.exit(f"{Fore.MAGENTA}Careful! day{day:02}.py already exists - aborting!{Fore.RESET}")

    template = Path("./template.init").read_text()
    template = template.replace("$", str(day)).replace("%", f"{day:02}")

    with solvers_base_dir.joinpath(f"{day:02}.py").open("w") as f:
        f.write(template)

    inputs_dir = solvers_base_dir.joinpath(f"inputs/{day:02}")
    inputs_dir.mkdir(exist_ok=False)
    inputs_dir.joinpath("main.txt").touch()
    inputs_dir.joinpath("test.txt").touch()

    print(
        f"{Fore.MAGENTA} Day {day:02} input directory and solve file created! Good luck! 🎅🎄❄️{Fore.RESET}"
    )


def main():
    parser = argparse.ArgumentParser(prog="aoc-2026", description="Advent of Code 2026 Solver")
    parser.add_argument("day", type=int, help="Which day number")
    parser.add_argument(
        "--init", action="store_true", help="Whether to init a day instead of solving."
    )
    args = parser.parse_args()

    init(args.day) if args.init else solve(args.day)


if __name__ == "__main__":
    main()
