def read_lines(fname):
    with open(fname, "r") as f:
        return f.readlines()


def question(fname, sortkey):
    lines = [int(x) for x in read_lines(fname)]
    freq = {}
    for x in lines:
        freq[x] = freq.setdefault(x, 0) + 1
    res = sorted(freq.items(), key=sortkey)
    first_three = [x[0] for x in res[:3]]
    return first_three[0] * first_three[1] * first_three[2]


def question_one(fname):
    return question(fname, sortkey=lambda x: -x[1])


def question_two(fname):
    return question(fname, sortkey=lambda x: x[1])


def main():
    print(question_one("input.txt"))
    print(question_two("input.txt"))


if __name__ == "__main__":
    main()
