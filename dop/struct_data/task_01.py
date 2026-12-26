# Задача 1: Статистика по полу. Модель: tuple.

from load_data import load


def task1(rows):
    groups = {}
    for r in rows:
        t = (
            r["surname"], r["name"], r["gender"],
            float(r["rate_r"]), float(r["rate_m"]),
            float(r["rate_i"]), float(r["rate_s"]),
        )
        groups.setdefault(t[2], []).append(t)

    print("Пол  Кол-во  Ср.rate_r  Ср.rate_m  Ср.rate_i  Ср.rate_s  Макс  Мин")
    for g, arr in groups.items():
        n = len(arr)
        avg = lambda idx: sum(x[idx] for x in arr) / n
        sums = [x[6] for x in arr]
        print(
            g, n,
            round(avg(3), 1), round(avg(4), 1),
            round(avg(5), 1), round(avg(6), 1),
            max(sums), min(sums),
            sep="  "
        )


if __name__ == "__main__":
    task1(load())
