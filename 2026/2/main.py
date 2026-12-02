def read(fname):
    with open(fname, "r") as f:
        return f.read()[:-1]


def compute_distances(waypoints):
    res = {}
    for i, start in enumerate(waypoints):
        for j in range(len(waypoints)):
            if j == 0:
                res.setdefault(start, {})[start] = len(waypoints)
                continue
            end_idx = (i + j) % len(waypoints)
            end = waypoints[end_idx]
            res.setdefault(start, {})[end] = j
    return res


distances = compute_distances("roygbv")


def question_one(program):
    curr = "r"
    distance = 0
    for instruction in program:
        curr_distance = distances[curr][instruction]
        distance += curr_distance
        curr = instruction
    return distance


def question_two(program):
    remaining = {}
    for instruction in program:
        remaining[instruction] = remaining.setdefault(instruction, 0) + 1
    curr = "r"
    distance = 0
    while remaining:
        all_distance = distances[curr].items()
        next_instruction, next_distance = sorted(
            [x for x in all_distance if x[0] in remaining], key=lambda x: -x[1]
        )[0]
        remaining[next_instruction] -= 1
        if remaining[next_instruction] == 0:
            remaining.pop(next_instruction)
        curr = next_instruction
        distance += next_distance
    return distance


if __name__ == "__main__":
    fname = "input.txt"
    program = read(fname)
    print(question_one(program))
    print(question_two(program))
