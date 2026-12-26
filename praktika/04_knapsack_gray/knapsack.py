import sys
import time
import random


def make_items(n):
    random.seed(42)
    base = [
        (1, 74, 547), (2, 94, 382), (3, 74, 286), (4, 98, 793),
        (5, 76, 395), (6, 58, 355), (7, 93, 266), (8, 67, 153),
        (9, 43, 881), (10, 43, 955),
    ]
    items = list(base[:n])
    for i in range(len(items) + 1, n + 1):
        items.append((i, random.randint(30, 100), random.randint(150, 1000)))
    return items


def iter_subsets_masks(items):
    n = len(items)
    for mask in range(1 << n):
        subset = []
        for i in range(n):
            if mask & (1 << i):
                subset.append(items[i])
        yield subset


def iter_subsets_string(items):
    n = len(items)
    for num in range(2 ** n):
        combo = bin(num)[2:].zfill(n)
        yield [items[i] for i, ch in enumerate(combo) if ch == '1']


def solve_masks(items, upper):
    best_w = best_v = 0
    best_taken = []
    for subset in iter_subsets_masks(items):
        w = 0
        for elm in subset:
            w += elm[1]
            if w > upper:
                break
        else:
            v = sum(elm[2] for elm in subset)
            if v > best_v:
                best_w, best_v = w, v
                best_taken = subset[:]
    return best_w, best_v, best_taken


def solve_string(items, upper):
    best_w = best_v = 0
    best_taken = []
    for subset in iter_subsets_string(items):
        w = 0
        for elm in subset:
            w += elm[1]
            if w > upper:
                break
        else:
            v = sum(elm[2] for elm in subset)
            if v > best_v:
                best_w, best_v = w, v
                best_taken = subset[:]
    return best_w, best_v, best_taken


def solve_gray(items, upper):
    n = len(items)
    taken = [False] * n
    cur_w = cur_v = 0
    best_w = best_v = 0
    best_taken = []
    prev = 0

    for i in range(1 << n):
        g = i ^ (i >> 1)
        if i:
            diff = prev ^ g
            j = diff.bit_length() - 1
            if g & diff:
                taken[j] = True
                cur_w += items[j][1]
                cur_v += items[j][2]
            else:
                taken[j] = False
                cur_w -= items[j][1]
                cur_v -= items[j][2]
        if cur_w <= upper and cur_v > best_v:
            best_w, best_v = cur_w, cur_v
            best_taken = [items[k] for k in range(n) if taken[k]]
        prev = g
    return best_w, best_v, best_taken


def bench(fn, items, upper):
    t = time.perf_counter()
    res = fn(items, upper)
    return time.perf_counter() - t, res


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    upper = 300
    items = make_items(n)
    print(f"n = {n}, upper = {upper}")
    for name, fn in [("masks", solve_masks), ("string", solve_string), ("gray", solve_gray)]:
        dt, (w, v, taken) = bench(fn, items, upper)
        print(f"{name:8s} time={dt:.4f}  best_value={v}  weight={w}  taken_ids={[x[0] for x in taken]}")
