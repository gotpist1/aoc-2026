from utils.input_utils import read_input, parse_input
from microwave_operations import FancyMicroWave
import re

def part1(data):
    """Solve part 1 of the puzzle."""
    instructions = re.findall(r'\[(.*?)]', data)
    fancy_microwave = FancyMicroWave(instructions)
    reachable = {0}
    current_level = {0}
    for press_number in range(3):
        next_level = set()
        for value in current_level:
            for button in fancy_microwave.buttons:
                next_level.add(button(value))
        reachable |= next_level
        current_level = next_level

    return sum(reachable)


def part2(data):
    """Solve part 2 of the puzzle."""
    instructions = re.findall(r'\[(.*?)]', data)
    fancy_microwave = FancyMicroWave(instructions)
    seen = {0}
    to_visit = [0]
    while to_visit:
        value = to_visit.pop()
        for button in fancy_microwave.buttons:
            new_value = button(value)
            if new_value > 9999: continue
            if new_value not in seen:
                seen.add(new_value)
                to_visit.append(new_value)
    return sum(seen)


def main():
    data = read_input("input.txt")
    
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
