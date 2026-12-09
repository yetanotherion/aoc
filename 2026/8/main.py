def find_n(seed_len, o_char_idx):
    if o_char_idx < seed_len:
        return 0, o_char_idx

    char_idx = o_char_idx - seed_len

    def sum_n(x):
        return int(x * (x + 1) / 2)

    def inside(char_idx, n):
        n_start = sum_n(n - 1)
        if n_start <= char_idx < n_start + n:
            return n, char_idx - n_start

    l = 0
    r = char_idx + 2
    while l <= r:
        m = l + (r - l) // 2
        m_start = sum_n(m - 1)
        if char_idx < m_start:
            r = m - 1
        elif char_idx >= m_start + m:
            l = m + 1
        else:
            return m, char_idx - m_start


def resolve(seed, char_idx):
    if char_idx < len(seed):
        return seed[char_idx]
    n, idx_in_char = find_n(len(seed), char_idx)
    return resolve(seed, n - 1 + n - 1 - idx_in_char)


def question_one(seed, password_start, password_len):
    res = []
    for idx in range(password_start - 1, password_start - 1 + password_len):
        res.append(resolve(seed, idx))
    return "".join(res)


if __name__ == "__main__":
    seed, password_start, password_len = "rhkgtncq", 1320, 16
    print(question_one(seed, password_start, password_len))
    seed, password_start, password_len = "rhkgtncq", 1320 + 100000000000000, 16
    print(question_one(seed, password_start, password_len))
