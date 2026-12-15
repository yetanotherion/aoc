def read(fname):
    with open(fname) as f:
        return [list(l[:-1]) for l in f.readlines()]


LEFT, UP, RIGHT, DOWN = (0, -1), (-1, 0), (0, 1), (1, 0)


def compute_cost(grid):
    sum = 0
    cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

    for i, l in enumerate(grid):
        for j, c in enumerate(l):
            if c in ("#", "."):
                continue
            curr_cost = cost[c] * (1 + i + j * 1000)
            sum += curr_cost
    return sum


def constraints(char, l, u, r, d):
    if char == "F":
        return [
            l in ("#", "7", "J", "|", "."),
            u in ("#", "L", "J", "-", "."),
            r in ("-", "7", "J", "."),
            d in ("|", "L", "J", "."),
        ]
    elif char == "7":
        return [
            u in ("#", "L", "J", "-", "."),
            r in ("#", "F", "L", "|", "."),
            l in ("-", "F", "L", "."),
            d in ("|", "L", "J", "."),
        ]
    elif char == "L":
        return [
            l in ("#", "J", "7", "|", "."),
            d in ("#", "F", "7", "-", "."),
            u in ("|", "F", "7", "."),
            r in ("-", "J", "7", "."),
        ]
    elif char == "J":
        return [
            r in ("#", "F", "L", "|", "."),
            d in ("#", "F", "7", "-", "."),
            u in ("|", "F", "7", "."),
            l in ("-", "F", "L", "."),
        ]
    elif char == "-":
        return [
            u in ("#", "J", "L", "-", "."),
            d in ("#", "F", "7", "-", "."),
            l in ("-", "F", "L", "."),
            r in ("-", "J", "7", "."),
        ]
    elif char == "|":
        return [
            l in ("#", "7", "J", "|", "."),
            r in ("#", "L", "F", "|", "."),
            u in ("|", "F", "7", "."),
            d in ("|", "L", "J", "."),
        ]
    else:
        assert False


def inside(grid, p):
    i, j = p
    return 0 <= i < len(grid) and 0 <= j < len(grid[0])


def get_idx(grid, i, j, overrides=None):
    if not inside(grid, (i, j)):
        return "#"
    if overrides is not None and (i, j) in overrides:
        return overrides[(i, j)]
    return grid[i][j]


def compute_candidates(grid, i, j, overrides=None):
    neighbours_idx = [(i + di, j + dj) for (di, dj) in [LEFT, UP, RIGHT, DOWN]]
    next_candidates = [
        p
        for p in neighbours_idx
        if get_idx(grid, p[0], p[1], overrides=overrides) == "."
    ]
    # if curr == "#":
    #     return next_candidates, []
    # if curr != ".":
    #     return next_candidates, [curr]
    [l, u, r, d] = [
        get_idx(grid, i + di, j + dj, overrides=overrides)
        for (di, dj) in [LEFT, UP, RIGHT, DOWN]
    ]
    return next_candidates, [
        x for x in ["F", "7", "L", "J", "-", "|"] if all(constraints(x, l, u, r, d))
    ]


def resolve_grid(fname):
    grid = read(fname)
    to_observe = []
    for i, l in enumerate(read(fname)):
        for j, c in enumerate(l):
            if c == ".":
                to_observe.append((i, j))
    while to_observe:
        next_to_observe = []
        for i, j in to_observe:
            next_candidates, remaining_candidate = compute_candidates(grid, i, j)
            # print(next_candidates, remaining_candidate)
            if len(remaining_candidate) == 1:
                grid[i][j] = remaining_candidate[0]
                next_to_observe.extend(next_candidates)
        to_observe = list(set(next_to_observe))
    return grid


def move_symbol(before, now, symbol):
    before_location = before[0] - now[0], before[1] - now[1]
    movement = None
    if symbol == "F":
        if before_location == DOWN:
            movement = RIGHT
        elif before_location == RIGHT:
            movement = DOWN
        else:
            return None
    elif symbol == "L":
        if before_location == RIGHT:
            movement = UP
        elif before_location == UP:
            movement = RIGHT
        else:
            return None
    elif symbol == "J":
        if before_location == LEFT:
            movement = UP
        elif before_location == UP:
            movement = LEFT
        else:
            return None
    elif symbol == "7":
        if before_location == LEFT:
            movement = DOWN
        elif before_location == DOWN:
            movement = LEFT
        else:
            return None
    elif symbol == "-":
        if before_location == LEFT:
            movement = RIGHT
        elif before_location == RIGHT:
            movement = LEFT
        else:
            return None
    elif symbol == "|":
        if before_location == DOWN:
            movement = UP
        elif before_location == UP:
            movement = DOWN
        else:
            return None
    else:
        assert None
    return now[0] + movement[0], now[1] + movement[1]


def move_on_path(grid, before, now, overrides, seen, expected_seen):
    ni, nj = now
    symbol = get_idx(grid, ni, nj, overrides=overrides)
    while symbol != ".":
        seen.add(now)
        next_coord = move_symbol(before, now, symbol)
        if next_coord is None:
            return None
        if next_coord in seen:
            if len(seen) < expected_seen:
                return None
            return next_coord
        # seen.add(next_coord)
        before = now
        now = next_coord
        ni, nj = now
        symbol = get_idx(grid, ni, nj, overrides=overrides)
    return before, now

def print_grid_w_overrides(grid, overrides):
    new_grid = [list(l) for l in grid]
    for ij, v in overrides.items():
        i, j = ij
        new_grid[i][j] = v
    print('-----')
    for l in new_grid:
        print(''.join(l))
    print('-----')

def resolve_grid_two(fname):
    grid = resolve_grid(fname)
    to_see = 0
    #seen = set([(0, 0)])
    for i, l in enumerate(grid):
        for j, c in enumerate(l):
            if c == "#":
                continue
            to_see += 1
    nb_items = to_see
    max_i, max_j = len(grid) - 1, len(grid[0]) - 1
    to_observe = [(["F"], set([(0, 0)]), (1, 0), (0, 0), {}),
                  # (set([(0, 0)]), (0, 1), (0, 0), {}),
                  # (set([(max_i, 0)]), (max_i - 1, 0), (max_i, 0), {}),
                  # (set([(max_i, 0)]), (max_i, 1), (max_i, 0), {}),
                  # (set([(0, max_j)]), (0, max_j - 1), (0, max_j), {}),
                  # (set([(0, max_j)]), (1, max_j), (0, max_j), {}),
                  # (set([(max_i, max_j)]), (max_i - 1, max_j), (max_i, max_j), {}),
                  # (set([(max_i, max_j)]), (max_i, max_j - 1), (max_i, max_j), {})
        ]
    tried_already = {}

    def val_tried_already(tried_already, i, j, r, seen):
        curr = tried_already.get((i, j, r), r)
        for l in curr:
            if l in seen:
                return True
        return False

    #freq = {}
    while to_observe:
        remaining_candidates, seen, from_i_j, (i, j), overrides = to_observe.pop(0)
        #v = sorted(freq.items(), key=lambda x: -x[1])[:5]
        #print(len(seen), nb_items, len(to_observe), from_i_j, (i, j))
        #if len(seen) >= 13430:
        #    overrides[(i, j)] = "X"
        #    print_grid_w_overrides(grid, overrides)
        #    assert False
        # print_grid_w_overrides(grid, overrides)
        #_, remaining_candidates = compute_candidates(grid, i, j, overrides=overrides)
        #print(f"remaining_candidates: {len(remaining_candidates)}, {grid[i][j]}")
        for r in remaining_candidates:
            if len(seen) >= 13430:
                print(len(seen), nb_items, len(to_observe), from_i_j, get_idx(grid, from_i_j[0], from_i_j[1], overrides), (i, j), r)
                overrides = {k: "X" for k in overrides.keys()}
                print_grid_w_overrides(grid, overrides)
                assert False
            #curr = freq.setdefault((i, j, r), 0)
            #freq[(i, j, r)] = curr + 1
            #context = (get_idx(grid, i + di, j + dj, overrides) for (di, dj) in (UP, LEFT, RIGHT, DOWN))
            #if r in tried_already.get(context, []):
            #    continue
            if val_tried_already(tried_already, i, j, r, seen):
                continue
            new_seen = seen.copy()
            new_overrides = overrides.copy()
            new_overrides[(i, j)] = r
            new_seen.add((i, j))
            next_p = move_on_path(
                grid, from_i_j, (i, j), new_overrides, new_seen, nb_items
            )
            if next_p is None:
                tried_already.setdefault((i, j, r), []).append(seen)
                continue
            if len(new_seen) == nb_items:
                for (i, j), v in new_overrides.items():
                    grid[i][j] = v
                return grid
            before, now = next_p
            _, new_candidates = compute_candidates(grid, now[0], now[1], overrides=new_overrides)

            if not new_candidates:
                tried_already.setdefault((i, j, r), []).append(seen)
                continue
            to_observe.append((new_candidates, new_seen, before, now, new_overrides))
        to_observe = sorted(to_observe, key=lambda x: (-len(x[1])))
    return grid


def print_grid(grid):
    for l in grid:
        print("".join(l))


def question_one(fname):
    grid = resolve_grid(fname)
    # print_grid(grid)
    return compute_cost(grid)


def question_two(fname):
    grid = resolve_grid_two(fname)
    # print_grid(grid)
    return compute_cost(grid)


if __name__ == "__main__":
    assert question_one("input_small.txt") == 290521
    assert question_one("input_medium.txt") == 1853455
    assert question_one("input.txt") == 7948364570
    assert question_two("input_small.txt") == 662985
    assert question_two("input_medium.txt") == 2663193
    print(question_two("input.txt"))
    