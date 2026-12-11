import re


def readlines(fname):
    with open(fname) as f:
        return [l[:-1] for l in f.readlines()]


line_regexp = r"acc = (acc|-?\d+) ([+-]) (acc|-?\d+)(?: if acc ([<>]) (-?\d+))?"
line_regexp_simple = r"(acc|-?\d+) ([+-]) (acc|-?\d+)"

ACC, SUB, ADD, SUP, INF = range(5)


def parse(fname):
    lines = readlines(fname)

    def to_int(x):
        if x == "acc":
            return ACC
        return int(x)

    program = []
    for l in lines:
        m = re.match(line_regexp, l)
        g = m.groups()
        operator = ADD if g[1] == "+" else SUB
        todo = (to_int(g[0]), operator, to_int(g[2]))
        cond = None
        if g[3] is not None:
            op = SUP if g[3] == ">" else INF
            cond = (op, to_int(g[4]))
        program.append((todo, cond))
    return program


def eval_cond(cond, value):
    if cond[0] == SUP:
        return value > cond[1]
    else:
        return value < cond[1]


def eval_cond_in_interval(cond, interval_start, interval_len):
    op, val = cond
    interval_end = interval_start + interval_len - 1
    if op == SUP:
        if interval_end <= val:
            return None
        new_start = max(interval_start, val + 1)
        new_len = interval_end - new_start + 1
        return new_start, new_len
    else:
        if interval_start >= val:
            return None
        new_end = min(interval_end, val - 1)
        new_len = new_end - interval_start + 1
        return interval_start, new_len


def eval_not_cond_in_interval(cond, interval_start, interval_len):
    op, val = cond
    if op == INF:
        return eval_cond_in_interval((SUP, val - 1), interval_start, interval_len)
    else:
        return eval_cond_in_interval((INF, val + 1), interval_start, interval_len)


def eval(program, start):
    acc = start
    for p, cond in program:
        l, op, r = p
        if cond is not None:
            should_run = eval_cond(cond, acc)
            if not should_run:
                continue
        if op == ADD:
            if l == ACC:
                to_add = r
            else:
                to_add = l
            acc += to_add
        else:
            assert op == SUB
            if r == ACC:
                acc = l - acc
            else:
                assert l == ACC
                acc = acc - r
    return acc


def question_one(fname):
    program = parse(fname)
    return eval(program, 2026)


def compute_reverse(target, program):
    (l, op, r), cond = program
    if op == ADD:
        if l == ACC:
            source = target - r
        else:
            source = target - l
    else:
        if l == ACC:
            source = target + r
        else:
            source = l - target
    return source


def reverse(interval_start, interval_len, program):
    _, cond = program
    l = compute_reverse(interval_start, program)
    r = compute_reverse(interval_start + interval_len - 1, program)
    new_start = min(l, r)
    new_end = max(l, r)
    new_len = new_end - new_start + 1
    if not cond:
        return [(new_start, new_len)]
    res = []
    new_interval = eval_cond_in_interval(cond, new_start, new_len)
    if new_interval:
        res.append(new_interval)
    new_not_interval = eval_not_cond_in_interval(cond, interval_start, interval_len)
    if new_not_interval:
        res.append(new_not_interval)
    return res


def compress(targets):
    res = []
    if not targets:
        return
    curr_start, curr_len = targets.pop(0)
    while targets:
        next_start, next_len = targets.pop(0)
        next_end = next_start + next_len - 1
        curr_end = curr_start + curr_len - 1
        if curr_end < next_start - 1:
            res.append((curr_start, curr_len))
            curr_start, curr_len = next_start, next_len
            continue
        joined_end = max(next_end, curr_end)
        curr_len = joined_end - curr_start + 1
    res.append((curr_start, curr_len))
    return res


def question_two(target, fname):
    res = [(target, 1)]
    program = parse(fname)
    for i, program_l in enumerate(reversed(program)):
        new_res = []
        for interval_start, interval_len in res:
            new_res.extend(reverse(interval_start, interval_len, program_l))
        res = compress(sorted(new_res))
    return sum(x[1] for x in res)


if __name__ == "__main__":
    print(question_one("input.txt"))
    print(question_two(2026, "input.txt"))
