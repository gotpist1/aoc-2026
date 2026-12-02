from utils.input_utils import read_input, parse_input

waypoints_dict = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}

def calculate_distance(program, start_pos_char='r', ordered=False):
    if ordered:
        program = sorted(program, key="rvbgyo".index)
    total = 0
    current = start_pos_char
    for pos in program:
        total += ((waypoints_dict[pos] - waypoints_dict[current]) % 6) or 6
        current = pos
    return total

def part1(data):
    """Solve part 1 of the puzzle."""
    program = parse_input(data)[0]
    return calculate_distance(program)

def part2(data):
    """Solve part 2 of the puzzle."""
    return calculate_distance(parse_input(data)[0], ordered=True)

def main():
    data = read_input()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")

if __name__ == "__main__":
    main()
