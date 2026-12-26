# Задание: Апостериорная вероятность
# Вероятность болезни 10%, надёжность теста 90%, популяция 1000.
# Ответ: 50%.


def main():
    N = 1000
    p_sick = 0.1
    p_test_given_sick = 0.9
    p_test_given_healthy = 0.1

    sick = N * p_sick
    healthy = N - sick
    true_pos = sick * p_test_given_sick
    false_pos = healthy * p_test_given_healthy
    total_pos = true_pos + false_pos
    p = true_pos / total_pos

    print(f"Больных: {sick:.0f}")
    print(f"Здоровых: {healthy:.0f}")
    print(f"Истинно положительных: {true_pos:.0f}")
    print(f"Ложноположительных: {false_pos:.0f}")
    print(f"Всего положительных: {total_pos:.0f}")
    print(f"P(болен | тест+): {p:.2%}")


if __name__ == "__main__":
    main()
