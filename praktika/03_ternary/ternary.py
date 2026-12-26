import os


def to_ternary_balanced(decimal):
    if decimal == 0:
        return "0"
    n = decimal
    digits = []
    while n != 0:
        r = n % 3
        if r == 2:
            digits.append('T')
            n = (n + 1) // 3
        else:
            digits.append(str(r))
            n = (n - r) // 3
    return ''.join(reversed(digits))


def check_file(path):
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            if len(parts) < 2:
                continue
            dec = int(parts[0])
            expected = parts[1]
            got = to_ternary_balanced(dec)
            mark = '+' if got == expected else '-'
            print(f"{dec};{expected};{got};{mark}")


if __name__ == "__main__":
    print(to_ternary_balanced(15))
    path = os.path.join("files", "pairs-10-3.csv")
    check_file(path)
