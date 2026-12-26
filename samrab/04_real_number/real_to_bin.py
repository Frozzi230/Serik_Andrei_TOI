def int_to_bin(n):
    if n == 0:
        return '0'
    bits = []
    while n:
        bits.append(str(n % 2))
        n //= 2
    return ''.join(reversed(bits))


def frac_to_bin(num, den, precision=12):
    bits = []
    for _ in range(precision):
        num *= 2
        if num >= den:
            bits.append('1')
            num -= den
        else:
            bits.append('0')
        if num == 0:
            break
    return ''.join(bits)


def real_to_bin(s, precision=12):
    if '.' in s:
        ip, fp = s.split('.')
    else:
        ip, fp = s, '0'
    ip = int(ip)
    den = 10 ** len(fp)
    num = int(fp or '0')
    ib = int_to_bin(ip)
    fb = frac_to_bin(num, den, precision)
    return ib + ('.' + fb if fb else '')


if __name__ == "__main__":
    for s in ["12.625", "0.1", "100.0", "0.5", "12.3"]:
        print(s, "->", real_to_bin(s))
