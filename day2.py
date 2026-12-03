from lib.utils import get_puzzle_input
from collections import Counter

waypoint_order = 'roygbv'
waypoint_sequence = list(waypoint_order * 2)
program = ''.join([line.strip() for line in get_puzzle_input(2).splitlines()])

def part1():
    return get_program_distance(program)
    
def part2():
    return get_program_distance(get_optimized_program(program))

def get_distance_to_next_waypoint(current_waypoint: str, next_waypoint: str) -> int:
    current_waypoint_position = waypoint_sequence.index(current_waypoint)
    next_waypoint_position = waypoint_sequence.index(next_waypoint, current_waypoint_position + 1)
    
    return next_waypoint_position - current_waypoint_position

def get_program_distance(program: str) -> int:
    distance = get_distance_to_next_waypoint(waypoint_order[0], program[0])

    for position in range(len(program) - 1):
        distance += get_distance_to_next_waypoint(program[position], program[position + 1])

    return distance

def get_optimized_program(program: str) -> str:
    waypoint_occurences = Counter(list(program))
    optimized_program_order = 'rvbgyo'
    optimized_program = ''
    
    for waypoint in optimized_program_order:
        optimized_program += waypoint_occurences[waypoint] * waypoint

    return optimized_program