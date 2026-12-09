from sympy import symbols, linsolve, Matrix
import re

AT, FROM, BETWEEN, DELTA = range(4)

from_regexp = re.compile(r"([A-Z]+) is ([-+]\d+),([-+]\d+) from ([A-Z]+)")
at_regexp = re.compile(r"([A-Z]+) is at (\d+),(\d+)")
between_regexp = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


def parse(fname):
    with open(fname) as f:
        lines = [l[:-1] for l in f.readlines()]
    labels = set()
    instructions = []
    for line in lines:
        if "from" in line:
            matched = from_regexp.match(line)
            args = (
                matched.group(1),
                int(matched.group(2)),
                int(matched.group(3)),
                matched.group(4),
            )
            instructions.append((FROM, args))
            labels.add(args[0])
            labels.add(args[3])
        elif "at" in line:
            matched = at_regexp.match(line)
            args = matched.group(1), int(matched.group(2)), int(matched.group(3))
            labels.add(args[0])
            instructions.append((AT, args))
        elif "between" in line:
            matched = between_regexp.match(line)
            args = matched.group(1), matched.group(2), matched.group(3)
            instructions.append((BETWEEN, args))
            labels.add(args[0])
            labels.add(args[1])
            labels.add(args[2])
        else:
            assert False
    return instructions, labels


def compute_coordinates(fname):
    instructions, labels = parse(fname)

    labels = sorted(labels)

    variables = {label: Matrix(symbols(f"{label}_i {label}_j")) for label in labels}

    equations = []

    for inst, args in instructions:
        n = variables[args[0]]

        if inst == AT:
            _, i, j = args
            equations.extend(n - Matrix([i, j]))

        elif inst == FROM:
            _, di, dj, f = args
            equations.extend(n - variables[f] - Matrix([di, dj]))

        elif inst == BETWEEN:
            _, l, r = args
            equations.extend(2 * n - variables[l] - variables[r])

    unknowns = [v for label in labels for v in variables[label]]

    solutions = linsolve(equations, unknowns)

    if not solutions:
        raise ValueError("No solution")

    solution = dict(zip(unknowns, next(iter(solutions))))

    return {label: tuple(solution[v] for v in variables[label]) for label in labels}


def question_one(fname):
    return compute_coordinates(fname)["SHOVEL"]


def question_two(fname):
    return compute_coordinates(fname)["X"]


if __name__ == "__main__":
    print(question_one("input.txt"))
    print(question_two("input.txt"))
