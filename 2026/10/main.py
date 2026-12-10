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
        for (di, dj) in ((-1, 0), (1, 0), (0, -1), (0, 1)):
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


def solve(grid):
    starts = []
    shelters = []
    for i, l in enumerate(grid):
        for j, c in enumerate(l):
            if c == '@':
                starts.append((i, j))
            if c == 'S':
                shelters.append((i, j))
    distances = []
    for s in starts:
        d = shortest_path(s, grid)
        d_shelters = [d.get(sh) for sh in shelters if d.get(sh) is not None]
        assert len(d_shelters) == 1
        distances.append(d_shelters[0])
    return sum(distances)

def solve_two(grid):
    starts = []
    shelters = []
    for i, l in enumerate(grid):
        for j, c in enumerate(l):
            if c == '@':
                starts.append((i, j))
            if c == 'S':
                shelters.append((i, j))
    start = tuple(starts)
    distances = {start: 0}
    seen = set([start])
    to_explore = [start]
    while to_explore:
        curr_pos = to_explore.pop(0)
        print(len(to_explore))
        def move(i, j, di, dj):
            new_i = i + di
            new_j = j + dj
            if grid[new_i][new_j] == "#":
                return i, j
            return new_i, new_j

        for (di, dj) in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            new_pos = tuple([move(i, j, di, dj) for i, j in curr_pos])
            if new_pos in seen:
                continue
            seen.add(new_pos)
            distances[new_pos] = 1 + distances[curr_pos]
            if new_pos != tuple(shelters):
                to_explore.append(new_pos)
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
        print(curr)
        distances.append(curr)
    print(distances)
    res = 1
    for d in distances:
        res *= d
    return res

if __name__ == "__main__":
    print(question_one("input.txt"))
    print(question_two("input.txt"))