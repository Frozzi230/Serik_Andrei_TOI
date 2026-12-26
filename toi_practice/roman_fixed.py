# Исправленная версия перевода римских чисел (в исходных файлах
# dec_to_roman был объявлен дважды, а dec_to_roman_dict использовал список).

roman_map = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]


def dec_to_roman(dec):
    res = []
    for num, roman in roman_map:
        if dec == 0:
            break
        integer, dec = divmod(dec, num)
        res.append(roman * integer)
    return ''.join(res)


def roman_to_dec(s: str):
    vals = {"0": 0, "I": 1, "V": 5, "X": 10,
            "L": 50, "C": 100, "D": 500, "M": 1000}
    sm = 0
    s = s.upper() + "0"
    for i in range(len(s) - 1):
        curr, nxt = vals[s[i]], vals[s[i + 1]]
        sm += -curr if nxt > curr else curr
    return sm


if __name__ == "__main__":
    for x in [31, 1024, 900, 77, 9]:
        r = dec_to_roman(x)
        print(x, r, roman_to_dec(r))
