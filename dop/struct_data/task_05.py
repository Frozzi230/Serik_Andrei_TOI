# Задача 5: Сбалансированные абитуриенты. Модель: class.

from load_data import load


class AbClass:
    def __init__(self, r):
        self.surname = r["surname"]
        self.name = r["name"]
        self.r = int(r["rate_r"])
        self.m = int(r["rate_m"])
        self.i = int(r["rate_i"])
        self.s = int(r["rate_s"])

    def balanced(self):
        return max(self.r, self.m, self.i) - min(self.r, self.m, self.i) <= 10


def task5(rows):
    arr = [AbClass(r) for r in rows]
    arr = [a for a in arr if a.balanced()]
    arr.sort(key=lambda x: x.s, reverse=True)

    print("Сбалансированные - всего:", len(arr))
    for a in arr:
        print(f"{a.surname} {a.name}  {a.s}  ({a.r}, {a.m}, {a.i})")


if __name__ == "__main__":
    task5(load())
