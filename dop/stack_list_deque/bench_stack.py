# Задание: Stack
# Сравнение list-end (M1), list-begin (M2), deque-end (M3), deque-begin (M4).

import time
import sys
from collections import deque

SIZES = [1_000, 2_000, 4_000, 8_000, 16_000, 32_000, 64_000, 128_000]


def m1(n):
    a = []
    t = time.perf_counter()
    for i in range(n):
        a.append(i)
    for _ in range(n):
        a.pop()
    return time.perf_counter() - t


def m2(n):
    a = []
    t = time.perf_counter()
    for i in range(n):
        a.insert(0, i)
    for _ in range(n):
        a.pop(0)
    return time.perf_counter() - t


def m3(n):
    a = deque()
    t = time.perf_counter()
    for i in range(n):
        a.append(i)
    for _ in range(n):
        a.pop()
    return time.perf_counter() - t


def m4(n):
    a = deque()
    t = time.perf_counter()
    for i in range(n):
        a.appendleft(i)
    for _ in range(n):
        a.popleft()
    return time.perf_counter() - t


def bench_speed():
    print("N;M1;M2;M3;M4")
    for n in SIZES:
        t1 = m1(n)
        t2 = m2(n)
        t3 = m3(n)
        t4 = m4(n)
        print(f"{n};{t1:.6f};{t2:.6f};{t3:.6f};{t4:.6f}")


def bench_grow():
    print("\nРост allocated у list при append:")
    a = []
    prev = sys.getsizeof(a)
    print(f"len={0:4d}  size={prev}")
    for i in range(1, 200):
        a.append(i)
        cur = sys.getsizeof(a)
        if cur != prev:
            print(f"len={i:4d}  size={cur}  delta={cur - prev}")
            prev = cur


def bench_shrink():
    print("\nУменьшение allocated у list при pop:")
    a = list(range(200))
    prev = sys.getsizeof(a)
    for i in range(199, -1, -1):
        a.pop()
        cur = sys.getsizeof(a)
        if cur != prev:
            print(f"len={i:4d}  size={cur}  delta={cur - prev}")
            prev = cur


def bench_deque_grow():
    print("\nРост allocated у deque при append:")
    a = deque()
    prev = sys.getsizeof(a)
    print(f"len={0:4d}  size={prev}")
    for i in range(1, 300):
        a.append(i)
        cur = sys.getsizeof(a)
        if cur != prev:
            print(f"len={i:4d}  size={cur}  delta={cur - prev}")
            prev = cur


if __name__ == "__main__":
    bench_speed()
    bench_grow()
    bench_shrink()
    bench_deque_grow()
