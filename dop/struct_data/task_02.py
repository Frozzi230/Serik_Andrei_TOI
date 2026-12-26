# Задача 2: Категории. Модель: namedtuple.

from collections import namedtuple
from load_data import load

Ab = namedtuple("Ab", "surname name gender r m i s")


def task2(rows):
    students = [
        Ab(r["surname"], r["name"], r["gender"],
           int(r["rate_r"]), int(r["rate_m"]),
           int(r["rate_i"]), int(r["rate_s"]))
        for r in rows
    ]

    cats = {"Отличник": [], "Хорошист": [], "Троечник": []}
    for a in students:
        mn = min(a.r, a.m, a.i)
        if mn >= 90:
            cats["Отличник"].append(a)
        elif mn >= 70:
            cats["Хорошист"].append(a)
        else:
            cats["Троечник"].append(a)

    for name, arr in cats.items():
        arr.sort(key=lambda x: x.s, reverse=True)
        print(f"=== {name} ({len(arr)}) ===")
        for a in arr:
            print(f"{a.surname} {a.name} - {a.s}")


if __name__ == "__main__":
    task2(load())
