def readlines(fname):
    with open(fname) as f:
        return [l[:-1] for l in f.readlines()]


def compute_cost(line):
    min_prefix_end_idx = 1
    curr_idx_in_prefix = 0
    next_idx = 1
    curr_line = list(line[:])
    while next_idx < len(line):
        curr_char = curr_line[next_idx]
        curr_expected = curr_line[curr_idx_in_prefix]
        if curr_char != curr_expected:
            if curr_char == "?":
                curr_line[next_idx] = curr_expected
            elif curr_expected == "?":
                curr_line[curr_idx_in_prefix] = curr_char
            else:
                min_prefix_end_idx = min_prefix_end_idx + 1
                curr_idx_in_prefix = 0
                next_idx = min_prefix_end_idx
                curr_line = list(line[:])
        else:
            next_idx += 1
            curr_idx_in_prefix = (curr_idx_in_prefix + 1) % min_prefix_end_idx

    return min_prefix_end_idx


def question_one(fname):
    lines = readlines(fname)
    return sum([compute_cost(line) for line in lines])


def question_two(fname):
    lines = readlines(fname)
    return compute_cost("".join(lines))


if __name__ == "__main__":
    print(question_one("input.txt"))
    print(question_two("input.txt"))
