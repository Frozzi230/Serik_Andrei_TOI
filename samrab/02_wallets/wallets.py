# Задание: Три кошелька (Монти Холл).
# Выгоднее поменять выбор: вероятность выигрыша 2/3.

import random


def experiment(n=100_000):
    stay_wins = 0
    switch_wins = 0

    for _ in range(n):
        prize = random.randrange(3)
        choice = random.randrange(3)

        remaining = [i for i in range(3) if i != choice and i != prize]
        host_open = random.choice(remaining)

        options = [i for i in range(3) if i != choice and i != host_open]
        switch_choice = options[0]

        if choice == prize:
            stay_wins += 1
        if switch_choice == prize:
            switch_wins += 1

    print(f"Оставить: {stay_wins / n:.4f}")
    print(f"Поменять: {switch_wins / n:.4f}")


if __name__ == "__main__":
    experiment()
