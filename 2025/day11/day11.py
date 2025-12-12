from util.util import timeit

@timeit
def calculate_score_pt1(test: bool) -> int:
    if test:
        file = open("test.txt", "r")
    else:
        file = open("input.txt", "r")

    network = {}
    for line in file:
        line = line.strip()
        x = line.split(':')
        nodes = x[1].strip().split()
        network[x[0]] = nodes

    score = 0
    paths = [['you']]
    processing = True
    while processing:
        processing = False
        new_paths = []
        for i, path in enumerate(paths):
            if path[-1] == 'out':
                score += 1
                continue

            processing = True
            for node in network[path[-1]]:
                new_paths.append(path + [node])

        paths = new_paths

    return score


def navigate_network(node, end, visited_nodes, scores):
    # Destination node reached
    if node == end:
        return 1

    # Loop or output found
    if node in visited_nodes or node == "out":
        return 0

    # Returned cached value
    if node in scores:
        return scores[node]

    visited_nodes.add(node)
    score = sum([navigate_network(next_node, end, visited_nodes, scores) for next_node in network[node]])
    visited_nodes.remove(node)
    scores[node] = score
    return score

network = {}

@timeit
def calculate_score_pt2(test: bool) -> int:
    if test:
        file = open("test2.txt", "r")
    else:
        file = open("input.txt", "r")

    for line in file:
        line = line.strip()
        x = line.split(':')
        nodes = x[1].strip().split()
        network[x[0]] = nodes

    # Segment the network to ensure both ftt and dac reached
    # (Confirmed that no routes from dac to ftt exist)
    segment1 = navigate_network('svr', 'fft', set(), {})
    segment2 = navigate_network('fft', 'dac', set(), {})
    segment3 = navigate_network("dac", "out", set(), {})
    return segment1 * segment2 * segment3


if __name__ == '__main__':
    assert calculate_score_pt1(test=True) == 5
    score = calculate_score_pt1(test=False)
    print(f'Score: {score}')

    assert calculate_score_pt2(test=True) == 2
    score = calculate_score_pt2(test=False)
    print(f'Score: {score}')