# Задание из readme.md:
# 1) проверка анаграммы через сортировку, словарь, Counter, множество
# 2) проверка палиндрома

from collections import Counter


def is_anagram_sort(a, b):
    return sorted(a.lower()) == sorted(b.lower())


def is_anagram_dict(a, b):
    if len(a) != len(b):
        return False
    d = {}
    for ch in a.lower():
        d[ch] = d.get(ch, 0) + 1
    for ch in b.lower():
        d[ch] = d.get(ch, 0) - 1
        if d[ch] < 0:
            return False
    return all(v == 0 for v in d.values())


def is_anagram_counter(a, b):
    return Counter(a.lower()) == Counter(b.lower())


def is_anagram_set(a, b):
    # ВНИМАНИЕ: множество не учитывает кратность букв.
    # Подходит только если все буквы в словах уникальны.
    return set(a.lower()) == set(b.lower())


def is_palindrome(s):
    clean = ''.join(ch.lower() for ch in s if ch.isalnum())
    return clean == clean[::-1]


if __name__ == "__main__":
    pairs = [("бабка", "кабба"), ("кот", "ток"), ("аб", "ааб")]
    for a, b in pairs:
        print(f"{a} / {b}: sort={is_anagram_sort(a, b)}, "
              f"dict={is_anagram_dict(a, b)}, "
              f"counter={is_anagram_counter(a, b)}, "
              f"set={is_anagram_set(a, b)}")

    for w in ["шалаш", "А роза упала на лапу Азора", "привет"]:
        print(w, "->", is_palindrome(w))
