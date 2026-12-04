from utils.input_utils import read_input, parse_input

def smallest_instructions(barcode: str):
    for instruction_count in range(1, len(barcode) + 1):
        for instruction_index in range(instruction_count):
            colors_printed_by_instruction = barcode[instruction_index::instruction_count]
            known_colors = set(colors_printed_by_instruction) - {'?'}
            if len(known_colors) > 1:
                break
        else:
            return instruction_count
    return 0


def part1(data):
    """Solve part 1 of the puzzle."""
    barcodes = parse_input(data)
    num_instructions_total = 0
    for barcode in barcodes:
        num_instructions_total += smallest_instructions(barcode)
    return num_instructions_total


def part2(data):
    """Solve part 2 of the puzzle."""
    barcode = "".join(parse_input(data))
    return smallest_instructions(barcode)


def main():
    data = read_input("example.txt")
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
