import re

AT, FROM, BETWEEN, DELTA = range(4)

from_regexp = re.compile(r"([A-Z]+) is ([-+]\d+),([-+]\d+) from ([A-Z]+)")
at_regexp = re.compile(r"([A-Z]+) is at (\d+),(\d+)")
between_regexp = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


def parse(fname):
    with open(fname) as f:
        lines = [l[:-1] for l in f.readlines()]

    instructions = []
    for line in lines:
        if "from" in line:
            matched = from_regexp.match(line)
            args = matched.group(1), int(matched.group(2)), int(matched.group(3)), matched.group(4)
            instructions.append((FROM, args))
            reverse_args = args[3], -args[1], -args[2], args[0]
            instructions.append((FROM, reverse_args))
        elif "at" in line:
            matched = at_regexp.match(line)
            args = matched.group(1), int(matched.group(2)), int(matched.group(3))
            instructions.append((AT, args))
        elif "between" in line:
            matched = between_regexp.match(line)
            args = matched.group(1), matched.group(2), matched.group(3)
            instructions.append((BETWEEN, args))
            # X BETWEEN Y Z (Y X Z)
            # Y DELTA Z X
            # Z DELTA Y X
            instructions.append((DELTA, (args[1], args[2], args[0])))
            instructions.append((DELTA, (args[2], args[1], args[0])))
        else:
            assert(False)
    return instructions


def solve(inst, args, coordinates):
    assert inst != AT
    if inst == BETWEEN:
        n, l, r = args
        left_coord, right_coord = coordinates[l], coordinates[r]
        n_i = (left_coord[0] + right_coord[0]) // 2
        n_j = (left_coord[1] + right_coord[1]) // 2
        coordinates[n] = (n_i, n_j)
    elif inst == FROM:
        n, di, dj, f_l = args
        f = coordinates[f_l]
        n_i = f[0] + di
        n_j = f[1] + dj
        coordinates[n] = (n_i, n_j)
    elif inst == DELTA:
        n, o_l, d_l = args
        o, d = coordinates[o_l], coordinates[d_l]
        n_i = o[0] + d[0] - o[0]
        n_j = o[1] + d[1] - o[1]
        coordinates[n] = (n_i, n_j)
    else:
        assert False


def get_dependencies(label_dependencies, label, coordinates):
    seen = set()
    to_explore = [label]
    while to_explore:
        curr = to_explore.pop(0)
        for next_l in label_dependencies.get(curr):
            for n in next_l:
                if n not in seen:
                    #if n in coordinates:
                    #    continue
                    seen.add(n)
                    to_explore.append(n)
    return seen


def generate_graph(label_dependencies, coordinates, filename="dependencies", ):
    dependencies = {}
    from graphviz import Digraph
    graph = Digraph("Dependencies", format="svg")
    for k, d_l in label_dependencies.items():
        curr_dep = set()
        for dd in d_l:
            for d in dd:
                curr_dep.add(d)
        dependencies[k] = list(curr_dep)

    graph.attr(
        "node",
        shape="box",
        style="filled,rounded",
        fontcolor="white"
    )

    # Collect all nodes, including those without dependencies
    nodes = set(dependencies)

    for parents in dependencies.values():
        nodes.update(parents)

    # Create colored nodes
    for node in sorted(nodes):
        color = "green" if node in coordinates else "red" if node == "X" else "black"

        graph.node(
            str(node),
            label=str(node),
            fillcolor=color
        )

    # Create oriented edges
    for node, parents in dependencies.items():
        for parent in parents:
            graph.edge(str(parent), str(node))

    graph.render(filename, cleanup=True)

    return graph


def compute_coordinates(fname):
    instructions = parse(fname)
    coordinates = {}
    dependencies = []
    label_dependencies = {}
    for inst, args in instructions:
        if inst == AT:
            n, i, j = args
            coordinates[n] = (i, j)
            dependencies.append([])
        elif inst == FROM:
            n, di, dj, d = args
            dependencies.append([d])
            label_dependencies.setdefault(n, []).append([d])
        elif inst == BETWEEN:
            n, l, r = args
            dependencies.append([l, r])
            label_dependencies.setdefault(n, []).append([l, r])
        elif inst == DELTA:
            n, o, d = args
            dependencies.append([o, d])
            label_dependencies.setdefault(n, []).append([o, d])
        else:
            assert False
    to_solve = sorted(set(x[1][0] for x in instructions))
    solvable = [inst for (inst, dep) in zip(instructions, dependencies)
                if all(x in coordinates for x in dep) and inst[1][0] not in coordinates]
    while solvable:
        #print(len(coordinates))
        next_i, next_args = solvable.pop(0)
        solve(next_i, next_args, coordinates)
        solvable = [inst for (inst, dep) in zip(instructions, dependencies)
                    if all(x in coordinates for x in dep) and inst[1][0] not in coordinates]
    #remaining_to_solve = sorted([(x, get_dependencies(label_dependencies, x, coordinates)) for x in to_solve],
    #                            key=lambda x: len(x[1]))
    import cpmpy as cp
    max_i, max_j = max(i for (i, j) in coordinates.values()), max(j for (i, j) in coordinates.values())
    min_i, min_j = min(i for (i, j) in coordinates.values()), min(j for (i, j) in coordinates.values())
    variables = {}
    remaining_to_solve = set(to_solve) - set(coordinates)
    for s in remaining_to_solve:
        variables[s] = (cp.intvar(-max_i * 2, max_i * 2, name=f"p{s}_i"), cp.intvar(-max_j * 2, max_j * 2, name=f"p{s}_j"))
    constraints = []
    for p in remaining_to_solve:
        if coordinates.get(p):
            print(f"DIOS {p}")
    for i, args in instructions:
        if args[0] not in remaining_to_solve:
            continue
        def get_label(label, variables, coordinates):
            return coordinates.get(label, variables.get(label))

        if i == BETWEEN:
            n, l, r = args
            left_coord, right_coord = get_label(l, variables, coordinates), get_label(r, variables, coordinates)
            n_l = get_label(n, variables, coordinates)
            constraints.extend([n_l[0] == (left_coord[0] + right_coord[0]) // 2,
                                n_l[1] == (left_coord[1] + right_coord[1]) // 2])

        elif i == FROM:
            n, di, dj, f_l = args
            f = get_label(f_l, variables, coordinates)
            n_l = get_label(n, variables, coordinates)
            constraints.extend([n_l[0] == f[0] + di, n_l[1] == f[1] + dj])
        elif i == DELTA:
            n, o_l, d_l = args
            o, d = get_label(o_l, variables, coordinates), get_label(d_l, variables, coordinates)
            n_l = get_label(n, variables, coordinates)
            n_i = o[0] + d[0] - o[0]
            n_j = o[1] + d[1] - o[1]
            constraints.extend([n_l[0] == n_i, n_l[1] == n_j])

    model = cp.Model(constraints, maximize=variables["X"][0] + variables["X"][1])
    assert model.solve()
    if model.solve():
        return variables
        #return variables["X"][0], variables["X"][1]

    #for p, dependencies in remaining_to_solve:
    #    print(p, len(dependencies))
    #x_dependencies = get_dependencies(label_dependencies, "X", coordinates)
    #generate_graph({k: v for k, v in label_dependencies.items() if k in x_dependencies or k == "X"}, coordinates)



    #dependencies = get_dependencies(label_dependencies, "X", coordinates)
    #print(dependencies)
    #for x, args in instructions:
    #    if args[0] in coordinates:
    #        continue
    #    print(f"{x} {args}")
    # print(f"{len(coordinates)} / {len(to_solve)}")
    return coordinates


def question_one(fname):
    return
    #coordinates = compute_coordinates(fname)
    #return coordinates["SHOVEL"][0].value(), coordinates["SHOVEL"][1].value()


def question_two(fname):
    coordinates = compute_coordinates(fname)
    return coordinates["X"][0].value(), coordinates["X"][1].value()



if __name__ == "__main__":
    print(question_one("input.txt"))
    print(question_two("input.txt"))