import re
import heapq
from functools import cache

name_regexp = r'Room "([a-zA-Z0-9]+)":'


def readlines(fname):
    with open(fname) as f:
        return [l[:-1] for l in f.readlines()]


def parse_block(block):
    first_line = block.pop(0)

    m = re.match(name_regexp, first_line)
    name = m.group(1)
    block.pop(0)
    reccursive = []
    while block and block[0]:
        reccursive.append(block.pop(0))
    block.pop(0)
    mundane = []
    while block and block[0]:
        mundane.append(block.pop(0))
    if block:
        block.pop(0)
        block.pop(0)
    assert len(reccursive) == len(reccursive[0])
    assert len(reccursive) == len(mundane)
    assert len(mundane) == len(mundane[0])
    return (name, reccursive, mundane)


def to_tuple(grid):
    return tuple(tuple(l) for l in grid)


def parse(fname):
    lines = readlines(fname)
    names = {}
    while lines:
        name, reccursive, mundane = parse_block(lines)
        names[name] = (to_tuple(reccursive), to_tuple(mundane))
    return names


def is_extremity(i, j, max_ij):
    return i == 0 or i == max_ij or j == 0 or j == max_ij


def distance(grid, start):
    res = {start: 0}
    seen = set()
    to_explore = [start]
    while to_explore:
        i, j = to_explore.pop(0)
        for di, dj in ((-1, 0), (1, 0), (0, 1), (0, -1)):
            ni, nj = i + di, j + dj
            if not (0 <= ni < len(grid) and 0 <= nj < len(grid[0])):
                continue
            if grid[ni][nj] == "#":
                continue
            if (ni, nj) in seen:
                continue
            seen.add((ni, nj))
            res[(ni, nj)] = res[(i, j)] + 1
            to_explore.append((ni, nj))
    return [
        ((i, j), v)
        for (i, j), v in res.items()
        if (i, j) != start and is_extremity(i, j, len(grid) - 1)
    ]


def dijkstra(graph, source):
    res = {}
    res[source] = 0
    heap = []
    heapq.heappush(heap, (0, source))
    while heap:
        d, u = heapq.heappop(heap)
        if u in res and d > res[u]:
            continue
        for v, weight in graph.get(u, []):
            new_dist = d + weight
            if v not in res or new_dist < res[v]:
                res[v] = new_dist
                heapq.heappush(heap, (new_dist, v))
    return res


@cache
def analyse_grid(grid):
    extremities = []
    for i, l in enumerate(grid):
        for j, v in enumerate(l):
            if is_extremity(i, j, len(grid) - 1) and v != "#":
                extremities.append((i, j))
    res = {(i, j): distance(grid, (i, j)) for (i, j) in extremities}
    for s, dwl in res.items():
        for d, w in dwl:
            res.setdefault(d, []).append((s, w))
    return {k: list(set(l)) for k, l in res.items()}


def shift_coordinates(graph, i, j, coeff):
    i_delta = i * coeff
    j_delta = j * coeff
    new_res = {}
    for s, dwl in graph.items():
        new_res[(s[0] + i_delta), (s[1] + j_delta)] = [
            ((d[0] + i_delta, d[1] + j_delta), w) for (d, w) in dwl
        ]
    return new_res


def compute_graph(programs, cache, block, expansion):
    graphs = {}
    sig = (block, expansion)
    if sig in cache:
        return cache[sig]
    for i, l in enumerate(block):
        for j, v in enumerate(l):
            if expansion != 0:
                new_graph = compute_graph(
                    programs, cache, programs[v][0], expansion - 1
                )
            else:
                block = programs[v][1]
                new_graph = analyse_grid(programs[v][1])
            graph_i_j = shift_coordinates(
                new_graph, i, j, len(block) ** (expansion + 1)
            )
            graphs.update(graph_i_j)
    blocks_joined = {}
    max_ij = (len(block) ** (expansion + 2)) - 1
    for s, dwl in graphs.items():
        blocks_joined[s] = dwl
        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_s = s[0] + di, s[1] + dj
            if new_s in graphs:
                blocks_joined[s].append((new_s, 1))
    blocks_joined = {k: v for k, v in blocks_joined.items() if v}
    extremities = [s for s in graphs if is_extremity(s[0], s[1], max_ij)]
    res = {}
    for i, j in extremities:
        adjwl = dijkstra(blocks_joined, (i, j))
        new_rec = [
            (s, w)
            for (s, w) in adjwl.items()
            if is_extremity(s[0], s[1], max_ij) and w != 0
        ]
        if new_rec:
            res[(i, j)] = new_rec
    cache[sig] = res
    return res


def question_one(fname, prog_name, n_expansion):
    programs = parse(fname)
    start_point = programs[prog_name][0]
    cache = {}
    distances = compute_graph(programs, cache, start_point, n_expansion)
    max_ij = (len(start_point) ** (n_expansion + 2)) - 1
    l_r_distances = []
    for s, dwl in distances.items():
        for d, w in dwl:
            # print(s, d, w)
            if s[1] == 0 and d[1] == max_ij:
                l_r_distances.append(w)
    return min(l_r_distances)


if __name__ == "__main__":
    print(question_one("input.txt", "T", 8))
