def readlines(fname):
    with open(fname) as f:
        return [l[:-1] for l in f.readlines()]


def load_squares(fname):
    lines = readlines(fname)
    squares_at_i = {}
    squares = []
    for i, line in enumerate(lines):
        for j, char in enumerate(line):
            if char != "#":
                continue
            squares.append((i, j))
            squares_at_i.setdefault(i, []).append(j)
    return lines, squares, squares_at_i


def is_square(a, b, c, d):
    def distance(x, y):
        return (x[0] - y[0]) ** 2 + (x[1] - y[1]) ** 2

    diagonal_distances = {distance(b, c), distance(a, d)}
    return len(set(diagonal_distances)) == 1


def compute(fname, find_right_top_candidates):
    num_squares = 0
    lines, squares, squares_at_i = load_squares(fname)
    result = []
    result_sig = set()
    while squares:
        start_i, start_j = squares.pop(0)
        top_right = find_right_top_candidates(lines, start_i, start_j, squares_at_i)

        for candidate_i, candidate_j in top_right:
            j_delta = max(candidate_i, start_i) - min(candidate_i, start_i)
            i_delta = candidate_j - start_j
            bottom_left_i, bottom_left_j = start_i + i_delta, start_j - j_delta
            bottom_right_i, bottom_right_j = (
                candidate_i + i_delta,
                candidate_j - j_delta,
            )
            if (
                bottom_left_i < 0
                or bottom_left_i >= len(lines)
                or bottom_left_j < 0
                or bottom_left_j >= len(lines[0])
            ):
                continue
            if (
                bottom_right_i < 0
                or bottom_right_i >= len(lines)
                or bottom_right_j < 0
                or bottom_right_j >= len(lines[0])
            ):
                continue
            a, b, c, d = (
                (start_i, start_j),
                (candidate_i, candidate_j),
                (bottom_left_i, bottom_left_j),
                (bottom_right_i, bottom_right_j),
            )
            square_sig = tuple(sorted([a, b, c, d]))
            if not is_square(
                (start_i, start_j),
                (candidate_i, candidate_j),
                (bottom_left_i, bottom_left_j),
                (bottom_right_i, bottom_right_j),
            ):
                continue
            if len(set(square_sig)) != 4:
                continue
            if (
                lines[bottom_left_i][bottom_left_j] == "#"
                and lines[bottom_right_i][bottom_right_j] == "#"
            ):
                if square_sig in result_sig:
                    continue
                result.append((a, b, c, d))
                result_sig.add(square_sig)
                num_squares += 1
    return num_squares


def question_one_top_right(lines, start_i, start_j, squares_at_i):
    return [(start_i, j) for j in squares_at_i.get(start_i, []) if j > start_j]


def question_two_top_right(lines, start_i, start_j, squares_at_i):
    res = []
    for i in range(0, len(lines)):
        res.extend([(i, j) for j in squares_at_i.get(i, []) if j > start_j])
    return res


def question_one(fname):
    return compute(fname, question_one_top_right)


def question_two(fname):
    return compute(fname, question_two_top_right)


if __name__ == "__main__":
    print(question_one("input.txt"))
    print(question_two("input.txt"))
