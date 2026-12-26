def manual_utf8(ch):
    cp = ord(ch)
    b = bin(cp)[2:]

    if cp <= 0x7F:
        return [int('0' + b.zfill(7), 2)]

    if cp <= 0x7FF:
        bits = b.zfill(11)
        a, c = bits[:5], bits[5:]
        return [int('110' + a, 2), int('10' + c, 2)]

    if cp <= 0xFFFF:
        bits = b.zfill(16)
        a, c, d = bits[:4], bits[4:10], bits[10:]
        return [int('1110' + a, 2), int('10' + c, 2), int('10' + d, 2)]

    bits = b.zfill(21)
    a, c, d, e = bits[:3], bits[3:9], bits[9:15], bits[15:21]
    return [
        int('11110' + a, 2),
        int('10' + c, 2),
        int('10' + d, 2),
        int('10' + e, 2),
    ]


if __name__ == "__main__":
    for ch in "AЖ€😀":
        man = manual_utf8(ch)
        py = list(ch.encode('utf-8'))
        print(ch, ord(ch), bin(ord(ch)))
        print("  manual:", [hex(x) for x in man])
        print("  python:", [hex(x) for x in py])
        print("  equal: ", man == py)
        print("  decode:", bytes(man).decode('utf-8'))
