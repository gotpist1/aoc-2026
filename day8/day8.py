from utils.input_utils import read_input, parse_input

def get_password_attributes(lines):
    seed = lines[0].split(":")[1].strip()
    passw_start = lines[1].split(":")[1].strip()
    passw_length = lines[2].split(":")[1].strip()
    return seed, int(passw_start), int(passw_length)

def source_position(step, offset_in_block):
    return 2 * step - 2 - offset_in_block


def source_positions_by_loop(seed_length, first_position, count):
    length = seed_length
    step = 0
    while length + (step + 1) <= first_position:
        step += 1
        length += step
    block = step + 1
    offset_in_block = first_position - length
    sources = []
    for _ in range(count):
        sources.append(source_position(block, offset_in_block))
        offset_in_block += 1
        if offset_in_block == block:
            block += 1
            offset_in_block = 0
    return sources


def part1(data):
    """Solve part 1 of the puzzle."""
    lines = parse_input(data)
    seed, passw_start, passw_length = get_password_attributes(lines)
    new_seed = seed
    passw_min_length = passw_start + passw_length
    step=0
    while len(new_seed) < passw_min_length:
        step += 1
        new_seed += new_seed[step - 1 : step - 1 + step][::-1]
    return new_seed[passw_start - 1 : passw_start - 1 + passw_length]

def part2(data):
    """Solve part 2 of the puzzle."""
    lines = parse_input(data)
    seed, passw_start, passw_length = get_password_attributes(lines)
    first_position = passw_start + 100000000000000 - 1

    # every password letter is a copy of one letter near the front of the string
    sources = source_positions_by_loop(len(seed), first_position, passw_length)

    # build just enough of the front to contain every source letter, skipping the rest
    front = seed
    step = 0
    while len(front) <= max(sources):
        step += 1
        front += front[step - 1 : step - 1 + step][::-1]
    return "".join(front[source] for source in sources)


def main():
    data = read_input("input.txt")
    
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
