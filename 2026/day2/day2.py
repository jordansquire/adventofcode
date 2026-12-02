from collections import Counter

from util.util import timeit

rules = {
    ('r','o'): 1,
    ('r','y'): 2,
    ('r','g'): 3,
    ('r','b'): 4,
    ('r','v'): 5,
    ('o','y'): 1,
    ('o','g'): 2,
    ('o','b'): 3,
    ('o','v'): 4,
    ('o','r'): 5,
    ('y','g'): 1,
    ('y','b'): 2,
    ('y','v'): 3,
    ('y','r'): 4,
    ('y','o'): 5,
    ('g','b'): 1,
    ('g','v'): 2,
    ('g','r'): 3,
    ('g','o'): 4,
    ('g','y'): 5,
    ('b','v'): 1,
    ('b','r'): 2,
    ('b','o'): 3,
    ('b','y'): 4,
    ('b','g'): 5,
    ('v','r'): 1,
    ('v','o'): 2,
    ('v','y'): 3,
    ('v','g'): 4,
    ('v','b'): 5,
}


@timeit
def calculate_score_pt1(test: int) -> int:
    if test > 0:
        file = open(f"test{test}.txt", "r")
    else:
        file = open("input.txt", "r")

    instructions = file.readline()

    distance = 0
    cur_location = 'r'
    for instruction in instructions:
        if instruction == cur_location:
            distance += 6
        else:
            distance += rules[(cur_location,instruction)]
        cur_location = instruction

    return distance


@timeit
def calculate_score_pt2(test: int) -> int:
    if test > 0:
        file = open(f"test{test}.txt", "r")
    else:
        file = open("input.txt", "r")

    instructions = file.readline()
    char_count = Counter(instructions)

    distance = 6  # All routes have at least 1 'r' to start on so pre-count the first move to prevent messier logic
    priority = 'rvbgyo'
    prev_char = 'r'
    for char in priority:
        if char in char_count:
            distance += (char_count[char] - 1) * 6
            if prev_char != char:
                distance += rules[(prev_char, char)]
            prev_char = char

    return distance


if __name__ == '__main__':
    assert calculate_score_pt1(test=1) == 11
    assert calculate_score_pt1(test=2) == 30
    assert calculate_score_pt1(test=3) == 35
    score = calculate_score_pt1(test=0)
    print(f'Score: {score}')

    assert calculate_score_pt2(test=4) == 32
    assert calculate_score_pt2(test=5) == 33
    assert calculate_score_pt2(test=6) == 55
    assert calculate_score_pt2(test=7) == 103
    score = calculate_score_pt2(test=0)
    print(f'Score: {score}')