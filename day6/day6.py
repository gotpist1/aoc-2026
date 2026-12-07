import math
from collections import defaultdict
from collections import deque

from utils.input_utils import read_input, parse_input

KNOWN_LIGHTS = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}

# The 8 ways to rotate/mirror a square grid, as functions of (row, col)
ORIENTATIONS = [
    lambda row, col: (row, col),
    lambda row, col: (row, -col),
    lambda row, col: (-row, col),
    lambda row, col: (-row, -col),
    lambda row, col: (col, row),
    lambda row, col: (col, -row),
    lambda row, col: (-col, row),
    lambda row, col: (-col, -row),
]

def get_lights_dict_graph(lines):
    lights_dict_graph = defaultdict(set)
    for line in lines:
        light, neighbours_text = line.split('-')
        for neighbour in neighbours_text.split(','):
            lights_dict_graph[light].add(neighbour)
            lights_dict_graph[neighbour].add(light)

    return lights_dict_graph

def get_local_positions(graph):
    # Give every light a (row, col) in a grid where corner A is (0, 0) and corner B is (0, side - 1)
    side = math.isqrt(len(graph))
    corners = [light for light, neighbours in graph.items() if len(neighbours) == 2]
    corner_a = corners[0]
    distance_from_a = distances_from(graph, corner_a)
    corner_b = next(corner for corner in corners if distance_from_a[corner] == side - 1)
    distance_from_b = distances_from(graph, corner_b)

    positions = {}
    for light in graph:
        row = (distance_from_a[light] + distance_from_b[light] - (side - 1)) // 2
        col = distance_from_a[light] - row
        positions[light] = (row, col)
    return positions


def distances_from(graph, start):
    distance = {start: 0}
    queue = deque([start])
    while queue:
        light = queue.popleft()
        for neighbour in graph[light]:
            if neighbour not in distance:
                distance[neighbour] = distance[light] + 1
                queue.append(neighbour)
    return distance


def find_orientation_and_shift(local_positions, anchors):
    # Find the rotation/mirror and the translation that put every known light on its required coordinates
    first_light, (first_target_row, first_target_col) = next(iter(anchors.items()))
    for orient in ORIENTATIONS:
        oriented_row, oriented_col = orient(*local_positions[first_light])
        shift_row = first_target_row - oriented_row
        shift_col = first_target_col - oriented_col
        if all(
                (orient(*local_positions[light])[0] + shift_row, orient(*local_positions[light])[1] + shift_col) == target
                for light, target in anchors.items()
        ):
            return orient, (shift_row, shift_col)
    raise ValueError("No orientation matches the anchor lights")

def part1(data):
    """Solve part 1 of the puzzle."""
    lights_dict =  get_lights_dict_graph(parse_input(data))
    while len(lights_dict) > 1:
        outer_ring = {light for light, neighbours in lights_dict.items() if len(neighbours) < 4}
        for light in outer_ring:
            for neighbour in lights_dict[light]:
                if neighbour not in outer_ring:
                    lights_dict[neighbour].discard(light)
            del lights_dict[light]

    return next(iter(lights_dict))


def part2(data):
    """Solve part 2 of the puzzle."""
    target_light='2026'
    graph = get_lights_dict_graph(parse_input(data))
    local_positions = get_local_positions(graph)
    orient, (shift_row, shift_col) = find_orientation_and_shift(local_positions, KNOWN_LIGHTS)
    row, col = orient(*local_positions[target_light])
    return f"{row + shift_row},{col + shift_col}"


def main():
    data = read_input("input.txt")
    
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")


if __name__ == "__main__":
    main()
