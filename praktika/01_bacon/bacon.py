ALPH = "абвгдежзийклмнопрстуфхцчшщъыьэюя"


def to_bacon(text, sym=('a', 'b')):
    text = text.lower().replace('ё', 'е')
    clean = ''.join(ch if ch in ALPH else ' ' for ch in text)
    words = clean.split()
    res = []
    for word in words:
        bits = []
        for ch in word:
            v = ALPH.index(ch)
            for i in range(4, -1, -1):
                bits.append(sym[(v >> i) & 1])
        res.append(''.join(bits))
    return '|'.join(res)


def from_bacon(code, sym=('a', 'b')):
    code = code.replace(' ', '')
    out_words = []
    for word in code.split('|'):
        chars = []
        for i in range(0, len(word), 5):
            chunk = word[i:i + 5]
            if len(chunk) != 5:
                raise ValueError("Длина кода должна быть кратна 5")
            v = 0
            for ch in chunk:
                v = (v << 1) | (1 if ch == sym[1] else 0)
            chars.append(ALPH[v])
        out_words.append(''.join(chars))
    return ' '.join(out_words)


if __name__ == "__main__":
    text = "Привет мир"
    code = to_bacon(text)
    print("Текст:", text)
    print("Код:  ", code)
    print("Декод:", from_bacon(code))
