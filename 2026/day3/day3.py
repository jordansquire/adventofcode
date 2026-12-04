from functools import cache
from util.util import timeit

map = []
DIRECTIONS = [(1, 0), (0, 1), (1, 1)]


def populate_map(test: int):
    map.clear()
    check_position.cache_clear()
    if test > 0:
        file = open(f"test{test}.txt", "r")
    else:
        file = open("input.txt", "r")

    for y, line in enumerate(file):
        row = []
        for x, char in enumerate(line.strip()):
            row.append(char)
        map.append(row)


def valid_position(pos):
    """
    Check if the given position is within the map
    """
    return 0 <= pos[0] < len(map[0]) and 0 <= pos[1] < len(map)


@cache
def check_position(pos):
    """
    Check if a given position is occupied
    """
    if valid_position(pos):
        if map[pos[1]][pos[0]] == '#':
            return 1
    return 0


@timeit
def calculate_score_pt1(test: int) -> int:
    populate_map(test)

    score = 0
    for y, _ in enumerate(map):
        for x in range(len(map)):
            # Skip empty squares
            if map[y][x] != '#':
                continue

            offset = 1
            while True:
                # Check if we've stepped off the map
                if not valid_position((x + offset, y)):
                    break

                corners = 1
                for direction in DIRECTIONS:
                    # Check each corner
                    neighbor = (x + (direction[0] * offset), y + (direction[1] * offset))
                    corners += check_position(neighbor)

                if corners == 4:
                    score += 1

                offset += 1
    return score


@timeit
def calculate_score_pt2(test: int) -> int:
    populate_map(test)

    height = len(map)
    width = len(map[0]) if height > 0 else 0
    score = 0

    for y in range(height):
        for x in range(width):
            if map[y][x] != '#':
                continue

            # dx > 0 and dy >= 0 ensures each square is only counted once
            for dy in range(height - y):
                for dx in range(1, width - x):
                    # Check if the leftward-rotated corner stays within the left boundary
                    if x - dy < 0:
                        break

                    # Calculate the other 3 corners
                    c2 = (x + dx, y + dy)
                    c3 = (x - dy, y + dx)
                    c4 = (x + dx - dy, y + dy + dx)

                    if (check_position(c2) and
                        check_position(c3) and
                        check_position(c4)):
                        score += 1

    return score


if __name__ == '__main__':
    assert calculate_score_pt1(test=1) == 1
    assert calculate_score_pt1(test=2) == 1
    assert calculate_score_pt1(test=3) == 2
    assert calculate_score_pt1(test=4) == 2
    assert calculate_score_pt1(test=5) == 2
    assert calculate_score_pt1(test=6) == 5
    assert calculate_score_pt1(test=7) == 30
    score = calculate_score_pt1(test=0)
    print(f'Score: {score}')

    assert calculate_score_pt2(test=8) == 1
    assert calculate_score_pt2(test=9) == 6
    assert calculate_score_pt2(test=10) == 5
    assert calculate_score_pt2(test=11) == 196
    score = calculate_score_pt2(test=0)
    print(f'Score: {score}')