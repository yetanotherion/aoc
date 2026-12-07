def readlines(fname):
    with open(fname, "r") as f:
        return [l[:-1] for l in f.readlines()]


def parse(fname):
    lines = readlines(fname)
    adj = {}
    for l in lines:
        cs, r = l.split("-")
        c = int(cs)
        others = [int(x) for x in r.split(",")]
        for o in others:
            adj.setdefault(c, []).append(o)
            adj.setdefault(o, []).append(c)
    return adj


def compute_distance(adj, source):
    distance = {source: 0}
    to_explore = [source]
    while to_explore:
        curr = to_explore.pop(0)
        next = adj.get(curr, [])
        for n in next:
            if n in distance:
                continue
            distance[n] = distance[curr] + 1
            to_explore.append(n)
    return distance


def question_one(fname):
    adj = parse(fname)
    distances = [(k, max(compute_distance(adj, k).values())) for k in adj.keys()]
    res = min(distances, key=lambda x: x[1])
    return res[0]


def question_two(fname):
    target = 2026
    adj = parse(fname)
    distances = {k: compute_distance(adj, k) for k in adj.keys()}
    coordinates = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    def inside(i, j):
        return i >= 0 and j >= 0

    def check_distance(candidate_idx, candidate, target_idx):
        target = coordinates[target_idx]
        curr_distance = abs(candidate[0] - target[0]) + abs(candidate[1] - target[1])
        return curr_distance == distances[target_idx][candidate_idx]

    def check_distances(candidate_idx, candidate):
        if any(
            not check_distance(candidate_idx, candidate, k) for k in coordinates.keys()
        ):
            return False
        return True

    unlocked = []
    for c in coordinates:
        for p in adj.get(c, []):
            if p in coordinates:
                continue
            unlocked.append((c, p))
    while unlocked:
        previous, next = unlocked.pop(0)
        p = coordinates[previous]
        candidates = [
            (p[0] + di, p[1] + dj) for (di, dj) in [(1, 0), (-1, 0), (0, 1), (0, -1)]
        ]
        remaining = [
            (i, j)
            for (i, j) in candidates
            if inside(i, j) and check_distances(next, (i, j))
        ]

        if len(remaining) != 1:
            continue
        coordinates[next] = remaining[0]
        if next == target:
            return remaining[0]
        for p in adj.get(next, []):
            if p in coordinates:
                continue
            unlocked.append((next, p))
    return coordinates[target]


if __name__ == "__main__":
    print(question_one("input.txt"))
    print(question_two("input.txt"))
