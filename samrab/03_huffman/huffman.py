import csv
import heapq
import math
import os

CHOSEN = ['о', 'е', 'а', 'и', 'н', 'т', 'с', 'р', 'в', 'л']


def load_freq(path):
    freq = {}
    with open(path, encoding='utf-8') as f:
        r = csv.DictReader(f, delimiter=';')
        for row in r:
            ch = row['Буква'].lower()
            freq[ch] = float(row['Частота(%)'])
    return freq


class Node:
    def __init__(self, freq, ch=None, left=None, right=None):
        self.freq = freq
        self.ch = ch
        self.left = left
        self.right = right

    def __lt__(self, other):
        return (self.freq, self.ch or '') < (other.freq, other.ch or '')


def build_tree(freq):
    heap = [Node(w, ch) for ch, w in freq.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        heapq.heappush(heap, Node(a.freq + b.freq, None, a, b))
    return heap[0]


def make_codes(node, prefix='', out=None):
    if out is None:
        out = {}
    if node.ch is not None:
        out[node.ch] = prefix or '0'
    else:
        make_codes(node.left, prefix + '0', out)
        make_codes(node.right, prefix + '1', out)
    return out


def print_tree(node, indent=''):
    if node is None:
        return
    if node.ch is not None:
        print(f"{indent}{node.ch!r} ({node.freq})")
    else:
        print(f"{indent}* ({node.freq:.2f})")
        print_tree(node.left, indent + '  ')
        print_tree(node.right, indent + '  ')


def main():
    path = os.path.join("files", "symbols.csv")
    all_freq = load_freq(path)
    freq = {ch: all_freq[ch] for ch in CHOSEN if ch in all_freq}

    root = build_tree(freq)
    codes = make_codes(root)

    print("Дерево Хаффмана:")
    print_tree(root)

    print("\nКоды:")
    for ch in sorted(codes, key=lambda c: len(codes[c])):
        print(f"  {ch}: {codes[ch]}")

    word = "сети"
    bits = ''.join(codes[ch] for ch in word)
    uniform_len = math.ceil(math.log2(len(freq)))
    print(f"\nСлово: {word}")
    print(f"Хаффман:    {bits}  ({len(bits)} бит)")
    print(f"Равномерно: {len(word) * uniform_len} бит (по {uniform_len} бит/символ)")
    print(f"Экономия:   {len(word) * uniform_len - len(bits)} бит")


if __name__ == "__main__":
    main()
