def read(fname):
    with open(fname) as f:
        return [list(l[:-1]) for l in f.readlines()]


LEFT, UP, RIGHT, DOWN = (0, -1), (-1, 0), (0, 1), (1, 0)


def question_one(fname):
    grid = read(fname)
    to_observe = []
    for i, l in enumerate(read(fname)):
        for j, c in enumerate(l):
            if c == ".":
                to_observe.append((i, j))
    while to_observe:

        def inside(p):
            i, j = p
            return 0 <= i < len(grid) and 0 <= j < len(grid)

        next_to_observe = []
        for i, j in to_observe:

            def get_idx(i, j):
                if not inside((i, j)):
                    return "#"
                return grid[i][j]

            neighbours_idx = [(i, j - 1), (i - 1, j), (i, j + 1), (i + 1, j)]
            l, u, r, d = (
                get_idx(i, j - 1),
                get_idx(i - 1, j),
                get_idx(i, j + 1),
                get_idx(i + 1, j),
            )
            next_candidates = [p for p in neighbours_idx if get_idx(p[0], p[1]) == "."]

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
                return None

            remaining_candidate = [
                x
                for x in ["F", "7", "L", "J", "-", "|"]
                if all(constraints(x, l, u, r, d))
            ]
            if len(remaining_candidate) == 1:
                grid[i][j] = remaining_candidate[0]
                next_to_observe.extend(next_candidates)
        to_observe = list(set(next_to_observe))
    sum = 0
    cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

    for i, l in enumerate(grid):
        for j, c in enumerate(l):
            if c in ("#", "."):
                continue
            curr_cost = cost[c] * (1 + i + j * 1000)
            sum += curr_cost
        print("".join(l))
    return sum


if __name__ == "__main__":
    print(question_one("input_small.txt"))
    print("----")
    print(question_one("input_medium.txt"))
    print(question_one("input.txt"))
