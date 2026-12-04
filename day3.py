from lib.utils import get_puzzle_input

trees_map = get_puzzle_input(3).splitlines()

def part1():
    square_count = 0

    for x in range(len(trees_map[0])):
        for y in range(len(trees_map)):
            square_count += get_square_count((x, y))

    return square_count

def get_square_count(tree_position: tuple[int, int]) -> int:
    square_count = 0

    for side_length in range(1, len(trees_map) - tree_position[0]):
        if is_square(tree_position, side_length):
            square_count += 1

    return square_count

def is_square(tree_position, side_length) -> bool:
    x, y = tree_position

    if not is_tree(tree_position):
        return False
    
    if y + side_length >= len(trees_map):
        return False

    return is_tree((x, y + side_length)) and is_tree((x + side_length, y)) and is_tree((x + side_length, y + side_length))

def is_tree(tree_position: tuple[int, int]) -> bool:
    return trees_map[tree_position[0]][tree_position[1]] == '#'