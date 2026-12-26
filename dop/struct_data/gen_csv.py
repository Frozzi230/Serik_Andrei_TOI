# Генерация тестового CSV с абитуриентами.

import csv
import random
import os

MALE_SURNAMES = [
    "Абакумов", "Андреев", "Борисов", "Васильев", "Григорьев", "Дмитриев",
    "Егоров", "Зайцев", "Иванов", "Козлов", "Лебедев", "Макаров", "Новиков",
    "Орлов", "Павлов", "Романов", "Семёнов", "Тихонов", "Устинов", "Фёдоров",
    "Харитонов", "Цветков", "Чернов", "Шилов", "Щербаков", "Эрлих", "Юдин",
    "Яковлев", "Белов", "Гусев"
]
FEMALE_SURNAMES = [s + "а" for s in MALE_SURNAMES]

MALE_NAMES = [
    "Александр", "Алексей", "Андрей", "Артём", "Борис", "Виктор", "Дмитрий",
    "Евгений", "Иван", "Кирилл", "Максим", "Михаил", "Николай", "Олег", "Павел",
    "Роман", "Сергей", "Тимофей", "Филипп", "Юрий"
]
FEMALE_NAMES = [
    "Анна", "Екатерина", "Елена", "Ирина", "Ксения", "Мария", "Наталья", "Ольга",
    "Полина", "Светлана", "Татьяна", "Юлия", "Алина", "Дарья", "Елизавета",
    "Виктория", "Софья", "Валерия", "Вера", "Надежда"
]


def generate(count=600):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base_dir, "abiturients.csv")

    random.seed(2024)
    rows = []
    for _ in range(count):
        gender = random.choice(["male", "female"])
        if gender == "male":
            surname = random.choice(MALE_SURNAMES)
            name = random.choice(MALE_NAMES)
        else:
            surname = random.choice(FEMALE_SURNAMES)
            name = random.choice(FEMALE_NAMES)

        r = random.randint(50, 100)
        m = random.randint(50, 100)
        i = random.randint(50, 100)
        s = r + m + i

        rows.append({
            "surname": surname,
            "name": name,
            "gender": gender,
            "rate_r": r,
            "rate_m": m,
            "rate_i": i,
            "rate_s": s,
        })

    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["surname", "name", "gender",
                        "rate_r", "rate_m", "rate_i", "rate_s"]
        )
        w.writeheader()
        w.writerows(rows)

    print(f"Создан {path}, записей: {count}")


if __name__ == "__main__":
    generate()
