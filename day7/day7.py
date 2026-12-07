from utils.input_utils import read_input, parse_input
import re
from sympy import Symbol, Eq, linsolve
from collections import defaultdict
from typing import NamedTuple

AT_PATTERN      = re.compile(r'(\w+) is at (-?\d+),(-?\d+)')
OFFSET_PATTERN  = re.compile(r'(\w+) is ([+-]\d+),([+-]\d+) from (\w+)')
BETWEEN_PATTERN = re.compile(r'(\w+) is between (\w+) and (\w+)')

class Offset(NamedTuple):
    source: str
    dx: int
    dy: int

class Between(NamedTuple):
    first: str
    second: str

def map_to_dicts(lines):
    known_locations = {}
    rules = defaultdict(list)
    for line in lines:
        if match := AT_PATTERN.fullmatch(line):
            name, x, y = match.groups()
            known_locations[name] = (int(x),int(y))
        elif match := OFFSET_PATTERN.fullmatch(line):
            name, dx, dy, source = match.groups()
            rules[name].append(Offset(source, int(dx), int(dy)))
        elif match := BETWEEN_PATTERN.fullmatch(line):
            name, first, second = match.groups()
            rules[name].append(Between(first, second))
    return known_locations, rules

def locate_key(key, known_locations, rules):
    while key not in known_locations:
        known_before = len(known_locations)
        for rule_key in rules.keys():
            if rule_key in known_locations.keys():
                continue
            rules2 = rules[rule_key]
            for rule in rules2:
                match rule:
                    case Offset(source, dx, dy):
                        if source in known_locations:
                            source_x, source_y = known_locations[source]
                            location = (source_x + rule.dx, source_y + rule.dy)
                            known_locations[rule_key] = location
                    case Between(first, second):
                        if first in known_locations and second in known_locations:
                            first_x, first_y = known_locations[first]
                            second_x, second_y = known_locations[second]
                            location = ((first_x + second_x) // 2, (first_y + second_y) // 2)
                            known_locations[rule_key] = location
        if len(known_locations) == known_before:
            raise ValueError(f"Cannot locate {key}")
    return known_locations[key]

def solve_axis(key, known_locations, rules, axis):
    # Solve one coordinate (axis 0 = x, 1 = y) of `key` from all instructions as linear equations
    symbols = {}

    def symbol(name):
        if name not in symbols:
            symbols[name] = Symbol(name)
        return symbols[name]

    equations = []
    for name, coordinates in known_locations.items():
        equations.append(Eq(symbol(name), coordinates[axis]))
    for name, rule_list in rules.items():
        for rule in rule_list:
            match rule:
                case Offset(source, dx, dy):
                    equations.append(Eq(symbol(name), symbol(source) + (dx, dy)[axis]))
                case Between(first, second):
                    equations.append(Eq(2 * symbol(name), symbol(first) + symbol(second)))

    variables = list(symbols.values())
    (solution,) = linsolve(equations, variables)
    value = solution[variables.index(symbols[key])]
    if not value.is_number:
        raise ValueError(f"{key} is not determined by the instructions")
    return int(value)


def locate_key_by_equations(key, known_locations, rules):
    return solve_axis(key, known_locations, rules, 0), solve_axis(key, known_locations, rules, 1)


def part1(data):
    """Solve part 1 of the puzzle."""
    known_locations, rules = map_to_dicts(parse_input(data))
    return locate_key("SHOVEL", known_locations, rules)


def part2(data):
    """Solve part 2 of the puzzle."""
    # Needed another approach for part2, learned alot about linear equation and package sympy
    known_locations, rules = map_to_dicts(parse_input(data))
    return locate_key_by_equations("X", known_locations, rules)


def main():
    data = read_input("input.txt")
    
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
