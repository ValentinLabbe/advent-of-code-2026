from lib.utils import get_puzzle_input
from collections import Counter
import math

id_list = get_puzzle_input(1).splitlines();
id_occurences = Counter(id_list)

def part1():
    three_most_common = [int(id_occurence[0]) for id_occurence in id_occurences.most_common(3)]
    return math.prod(three_most_common)

def part2():
    three_least_common = [int(id_occurence[0]) for id_occurence in id_occurences.most_common()[-3:]]
    return math.prod(three_least_common)