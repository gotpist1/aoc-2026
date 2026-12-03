from utils.input_utils import read_input, parse_input, InputGrid

def part1(data):
    """Solve part 1 of the puzzle."""
    grid = InputGrid(parse_input(data))
    trees = {position for position, char in grid.grid_dict.items() if char == '#'}
    squares = 0
    for (top, left) in trees:
        max_side = min(grid.height - 1 - top, grid.width - 1 - left)
        for side in range(1, max_side + 1):
            bottom = top + side
            right  = left + side
            if (top, right) in trees and (bottom, left) in trees and (bottom, right) in trees:
                squares += 1
    return squares


def part2(data):
    """Solve part 2 of the puzzle."""
    grid = InputGrid(parse_input(data))
    trees = grid.filter_by_char("#")
    squares = 0
    for first_row, first_col in trees:
        for second_row, second_col in trees:
            if (first_row, first_col) == (second_row, second_col):
                continue
            delta_row = second_row - first_row
            delta_col = second_col - first_col
            turn_row, turn_col = delta_col, -delta_row
            third = (second_row + turn_row, second_col + turn_col)
            fourth = (first_row + turn_row, first_col + turn_col)
            if third in trees and fourth in trees:
                squares += 1
    return squares // 4


def main():
    data = read_input("input.txt")
    
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
