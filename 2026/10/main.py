import heapq


def readlines(fname):
    with open(fname) as f:
        return [l[:-1] for l in f.readlines()]


def parse(fname):
    lines = readlines(fname)
    grids = []
    curr_grid = []
    for l in lines:
        if l:
            curr_grid.append(l)
        else:
            grids.append(curr_grid[:])
            curr_grid = []
    grids.append(curr_grid)
    return grids


def shortest_path(start, grid):
    distances = {start: 0}
    seen = set(list(start))
    to_explore = [start]
    while to_explore:
        i, j = to_explore.pop(0)
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ni, nj = i + di, j + dj
            if (ni, nj) in seen:
                continue
            seen.add((ni, nj))
            if not (0 <= ni < len(grid) and 0 <= nj < len(grid[0])):
                continue
            if grid[ni][nj] == "#":
                continue
            distances[(ni, nj)] = distances[(i, j)] + 1
            to_explore.append((ni, nj))
    return distances


def shortest_distance(grid, start, shelters):
    d = shortest_path(start, grid)
    d_shelters = [d.get(sh) for sh in shelters if d.get(sh) is not None]
    assert len(d_shelters) == 1
    return d_shelters[0]


def solve(grid):
    starts = []
    shelters = []
    for i, l in enumerate(grid):
        for j, c in enumerate(l):
            if c == "@":
                starts.append((i, j))
            if c == "S":
                shelters.append((i, j))
    distances = []
    for s in starts:
        d = shortest_distance(grid, s, shelters)
        distances.append(d)
    return sum(distances)


def insert_or_update(heap, priorities, item, priority):
    priorities[item] = priority
    heapq.heappush(heap, (priority, item))


def pop(heap, priorities):
    while heap:
        priority, item = heapq.heappop(heap)

        if item in priorities and priorities[item] == priority:
            del priorities[item]
            return priority, item

    raise IndexError("Heap is empty")


def solve_two(grid):
    starts = []
    shelters = []
    for i, l in enumerate(grid):
        for j, c in enumerate(l):
            if c == "@":
                starts.append((i, j))
            if c == "S":
                shelters.append((i, j))
    start = tuple(starts)
    goal = tuple(shelters)
    heap = []
    priorities = {}
    h = {}
    distances = {}
    real_distance = {start: 0}

    def compute_h(node, h, distances):
        curr_distance = []
        if node in h:
            return h[node]
        for n in node:
            if n in distances:
                n_distance = distances[n]
            else:
                n_distance = distances.setdefault(
                    n, shortest_distance(grid, n, shelters)
                )
            curr_distance.append(n_distance)
        return h.setdefault(node, max(curr_distance))

    def move(i, j, di, dj):
        new_i = i + di
        new_j = j + dj
        if grid[new_i][new_j] == "#":
            return i, j
        return new_i, new_j

    insert_or_update(heap, priorities, start, compute_h(start, h, distances))

    while heap:
        _, curr_pos = pop(heap, priorities)
        if curr_pos == goal:
            return real_distance[curr_pos]

        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            new_pos = tuple([move(i, j, di, dj) for i, j in curr_pos])
            if (
                new_pos not in real_distance
                or real_distance[curr_pos] + 1 < real_distance[new_pos]
            ):
                real_distance[new_pos] = real_distance[curr_pos] + 1
                new_cost = real_distance[new_pos] + compute_h(new_pos, h, distances)
                insert_or_update(heap, priorities, new_pos, new_cost)
    return distances[tuple(shelters)]


def question_one(fname):
    grids = parse(fname)
    distances = [solve(grid) for grid in grids]
    res = 1
    for d in distances:
        res *= d
    return res


def question_two(fname):
    grids = parse(fname)
    distances = []
    for grid in grids:
        curr = solve_two(grid)
        distances.append(curr)
    res = 1
    for d in distances:
        res *= d
    return res


if __name__ == "__main__":
    print(question_one("input.txt"))
    print(question_two("input.txt"))
