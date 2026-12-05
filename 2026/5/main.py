[APPEND, MULT, DIV, SWAP, OCT, BKSP] = range(6)


def parse(instruction):
    if "->" in instruction:
        return (SWAP, (instruction[0], instruction[-1]))
    if "/" in instruction:
        return (DIV, int(instruction[1:]))
    if "*" in instruction:
        return (MULT, int(instruction[1:]))
    if instruction == "oct":
        return (OCT, None)
    if instruction == "bksp":
        return (BKSP, None)
    return (APPEND, int(instruction))


def compute(curr_value, instruction):
    a, v = instruction
    if a == APPEND:
        return curr_value * 10 + v
    if a == MULT:
        return curr_value * v
    if a == DIV:
        return curr_value // v
    if a == SWAP:
        new_value = str(curr_value).replace(v[0], v[1])
        return int(new_value)
    if a == OCT:
        return int(str(oct(curr_value))[2:])
    if a == BKSP:
        if curr_value < 10:
            return 0
        return curr_value // 10
    assert False


def question_one(input_data, n=3):
    instructions = [parse(l[1:-1]) for l in input_data.split(" ")]
    res = set()
    curr_iter = 0
    curr_start = [0]
    for _ in range(n):
        for program in instructions:
            for start in curr_start:
                res.add(compute(start, program))
        curr_start = list(res)
        curr_iter += 1
    return sum(res)


def question_two(input_data):
    instructions = [parse(l[1:-1]) for l in input_data.split(" ")]
    res = set()
    curr_start = [0]
    while True:
        for program in instructions:
            for start in curr_start:
                next = compute(start, program)
                if len(str(next)) > 4:
                    continue
                res.add(next)
        if res == set(curr_start):
            return sum(res)
        curr_start = list(res)


if __name__ == "__main__":
    input_data = "[1->9] [5] [/3] [0->1] [oct] [9] [*7] [bksp] [*9]"
    print(question_one(input_data))
    print(question_two(input_data))
