# Задание: Стеганография в BMP
# Запись битов в младшие разряды субпикселей RGB.
# Алфавит до 64 символов, 6 бит на символ.
# Символ конца записи — код 63.
# Поддержка только 24-битного BMP без сжатия.

ALPHABET = " абвгдеёжзийклмнопрстуфхцчшщъыьэюя0123456789.,!?;:-()\n#"
CHAR2CODE = {ch: i for i, ch in enumerate(ALPHABET)}
CODE2CHAR = {i: ch for ch, i in CHAR2CODE.items()}
END = 63


def load_bmp(path):
    data = bytearray(open(path, 'rb').read())
    if data[:2] != b'BM':
        raise ValueError("Не BMP")
    off = int.from_bytes(data[10:14], 'little')
    w = int.from_bytes(data[18:22], 'little', signed=True)
    h = int.from_bytes(data[22:26], 'little', signed=True)
    bpp = int.from_bytes(data[28:30], 'little')
    comp = int.from_bytes(data[30:34], 'little')
    if bpp != 24 or comp != 0:
        raise ValueError("Нужен 24-битный BMP без сжатия")
    bottom_up = h > 0
    h = abs(h)
    stride = (w * 3 + 3) // 4 * 4
    return data, off, w, h, stride, bottom_up


def pixel_offsets(data, off, w, h, stride, bottom_up):
    for row in range(h):
        file_row = h - 1 - row if bottom_up else row
        base = off + file_row * stride
        for col in range(w):
            p = base + col * 3
            yield p, p + 1, p + 2


def capacity_symbols(w, h):
    return (w * h * 3) // 6 - 1


def encode_bmp(src, dst, text):
    data, off, w, h, stride, bottom_up = load_bmp(src)
    total_bits = w * h * 3

    text = text.lower()
    bits = []
    for ch in text:
        code = CHAR2CODE.get(ch, CHAR2CODE['#'])
        for k in range(5, -1, -1):
            bits.append((code >> k) & 1)
    for k in range(5, -1, -1):
        bits.append((END >> k) & 1)

    if len(bits) > total_bits:
        raise ValueError(
            f"Не хватает ёмкости: нужно {len(bits)} бит, есть {total_bits}. "
            f"Максимум символов: {capacity_symbols(w, h)}"
        )

    it = iter(bits)
    stop = False
    for offsets in pixel_offsets(data, off, w, h, stride, bottom_up):
        for o in offsets:
            try:
                bit = next(it)
            except StopIteration:
                stop = True
                break
            data[o] = (data[o] & 0xFE) | bit
        if stop:
            break

    open(dst, 'wb').write(data)


def decode_bmp(src):
    data, off, w, h, stride, bottom_up = load_bmp(src)
    code = 0
    n = 0
    out = []

    for offsets in pixel_offsets(data, off, w, h, stride, bottom_up):
        for o in offsets:
            code = (code << 1) | (data[o] & 1)
            n += 1
            if n == 6:
                if code == END:
                    return ''.join(out)
                out.append(CODE2CHAR.get(code, '#'))
                code = 0
                n = 0
    return ''.join(out)


if __name__ == "__main__":
    import sys
    if len(sys.argv) >= 4 and sys.argv[1] == "encode":
        encode_bmp(sys.argv[2], sys.argv[3], "тестовая фраза!")
        print("OK")
    elif len(sys.argv) >= 2 and sys.argv[1] == "decode":
        print(decode_bmp(sys.argv[2]))
    else:
        print("Использование:")
        print("  python steg_bmp.py encode input.bmp output.bmp")
        print("  python steg_bmp.py decode output.bmp")
