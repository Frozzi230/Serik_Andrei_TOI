# Задача 4: Лучшие по предметам. Модель: dict.

from load_data import load


def task4(rows):
    data = []
    for r in rows:
        data.append({
            "name": r["surname"] + " " + r["name"],
            "rate_r": int(r["rate_r"]),
            "rate_m": int(r["rate_m"]),
            "rate_i": int(r["rate_i"]),
        })

    for subj in ("rate_r", "rate_m", "rate_i"):
        arr = sorted(data, key=lambda x: x[subj], reverse=True)
        print(f"=== {subj} ===")
        third = arr[2][subj]
        for i, x in enumerate(arr[:3], 1):
            print(f"{i}. {x['name']} — {x[subj]}")
        extra = sum(1 for x in arr[3:] if x[subj] == third)
        if extra:
            print(f"(ещё {extra} с баллом {third})")


if __name__ == "__main__":
    task4(load())
