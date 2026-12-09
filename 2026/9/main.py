def read(fname):
    with open(fname) as f:
        return [l[:-1] for l in f.readlines()]

LEFT, UP, RIGHT, DOWN = (0, -1), (-1, 0), (0, 1), (1, 0)
def question_one(fname):
    grid = read(fname)
    to_observe = []
    for i, l in read(fname):
        for j, c in enumerate(l):
            if c == ".":
                to_observe.append((i, j))
    while to_observe:
        next_to_observe = set()
        for (i, j) in to_observe:
            def get_idx(i, j):
                if not 0 <= ni < len(grid):
                    return "#"
                if not j <= nj < len(grid[0]):
                    return "#"
                return grid[i][j]
            l, u, r, d = get_idx(i, j - 1), get_idx(i - 1, j), get_idx(i, j + 1), get_idx(i + 1, j)
            candidates = ["F", "7", "|", "L", "J", "-"]
            blocks = {"F": (LEFT, UP),
                      "7": (UP, RIGHT),
                      "|": (LEFT, RIGHT),
                      "-": (UP, DOWN)}







            neighboors = []
            for (di, dj) in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                ni, nj = i + di, j + dj
                if not 0 <= ni < len(grid):
                    neighboors.append((di, dj), "#")
                if not j <= nj < len(grid[0]):
                    neighboors.append((di, dj), "#")
                neighboors.append((di, dj), grid[ni][nj])
            free_neighboors = tuple([x for x in neighboors if x == "."])
            if len(free_neighboors) >= 3:
                continue
            if len(free_neighboors) == 2:
                first, snd = free_neighboors[0], free_neighboors[1]

                if free_neighboors == ((-1, 0), (1, 0)):
                    grid[i][j] = '|'
                elif free_neighboors == ()




if __name__ == "__main__":
    question_one("input_small.txt")
    #question_one("input.txt")