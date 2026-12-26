# 1) правильная скобочная последовательность (стек)
# 2) префиксная, инфиксная, постфиксная запись (пример)
# 3) генерация кода Грея переворачиванием
# 4) функция для задач с масками

from collections import deque


def is_correct_brackets(s: str) -> bool:
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return not stack


def gen_code_gray(ln: int):
    if ln <= 0:
        return [""]
    res = ['0', '1']
    for _ in range(ln - 1):
        res = ['0' + x for x in res] + ['1' + x for x in reversed(res)]
    return res


def mask_subsets(items):
    n = len(items)
    for mask in range(1 << n):
        yield [items[i] for i in range(n) if mask & (1 << i)]


if __name__ == "__main__":
    tests = ["()", "([]{})", "([)]", "((("]
    for t in tests:
        print(t, "->", is_correct_brackets(t))

    print("Gray 3:", gen_code_gray(3))
    print("Subsets ABC:", list(mask_subsets(["A", "B", "C"])))
