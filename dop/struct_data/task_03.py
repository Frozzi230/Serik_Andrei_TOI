# Задача 3: Поиск по фамилии. Модель: dataclass.

from dataclasses import dataclass
from load_data import load


@dataclass
class Applicant:
    surname: str
    name: str
    gender: str
    rate_r: int
    rate_m: int
    rate_i: int
    rate_s: int


def task3(rows, prefix):
    data = [
        Applicant(r["surname"], r["name"], r["gender"],
                  int(r["rate_r"]), int(r["rate_m"]),
                  int(r["rate_i"]), int(r["rate_s"]))
        for r in rows
    ]

    found = [a for a in data if a.surname.lower().startswith(prefix.lower())]
    found.sort(key=lambda x: x.rate_s, reverse=True)

    print("Найдено:", len(found))
    for a in found:
        print(f"{a.surname} {a.name}  {a.rate_s}  {a.gender}")


if __name__ == "__main__":
    prefix = input("Введите фамилию или её часть: ")
    task3(load(), prefix)
