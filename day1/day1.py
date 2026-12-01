from utils.input_utils import read_input, parse_input
from collections import Counter
from math import prod

def top_n_by_count(lines, n=3, most_common=True):
    ranked = Counter(lines).most_common()
    chosen = ranked[:n] if most_common else ranked[-n:]
    return [int(value) for value, _ in chosen]

def part1(data):
    """Solve part 1 of the puzzle."""
    return prod(top_n_by_count(parse_input(data), most_common=True))


def part2(data):
    """Solve part 2 of the puzzle."""
    return prod(top_n_by_count(parse_input(data), most_common=False))


def main():
    data = read_input("input.txt")
    
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
