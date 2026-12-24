"""Certify a finite block complexity bound for the eight-symbol decoder."""

from flint import arb, ctx


def certified_word(start, count):
    guard = 48
    precision = 2 * (start + count - 1) + 3 + guard
    ctx.prec = precision + 96
    scaled = (48 * arb.const_euler()) * (1 << precision)
    prefix = scaled.floor().unique_fmpz()
    if prefix is None:
        raise ArithmeticError("interval crosses a binary endpoint")
    bits = format(int(prefix), "b")[-precision:].zfill(precision)
    word = bytearray()
    for k in range(start, start + count):
        offset = 2 * k
        # After multiplying by 8 the positive lift error is <40/4**k.
        if 2 * k < guard + 6 or "0" not in bits[offset + 3:offset + 3 + guard]:
            raise ArithmeticError(f"uncertified symbol at {k}")
        word.append(int(bits[offset:offset + 3], 2))
    return bytes(word)


def shortest_lasso(word):
    """Return (preperiod, period) minimizing their sum for a finite prefix."""
    rev = word[::-1]
    n = len(rev)
    if not n:
        raise ValueError("empty word")
    z = [0] * n
    left = right = 0
    best, period = 0, 1
    for i in range(1, n):
        if i < right:
            z[i] = min(right - i, z[i - left])
        while i + z[i] < n and rev[z[i]] == rev[i + z[i]]:
            z[i] += 1
        if i + z[i] > right:
            left, right = i, i + z[i]
        if z[i] > best:
            best, period = z[i], i
    return n - best - period, period


def main():
    start, count, width = 32, 200_000, 24
    word = certified_word(start, count)
    windows = {word[i:i + width] for i in range(count - width + 1)}
    if len(windows) != count - width + 1:
        raise ArithmeticError("repeated window")
    print("start, count, width, distinct:", start, count, width, len(windows))
    print("first 16:", list(word[:16]))
    pre, period = shortest_lasso(word)
    if word[pre + period:] != word[pre:-period]:
        raise ArithmeticError("period witness failed")
    print("preperiod, period, sum:", pre, period, pre + period)


if __name__ == "__main__":
    main()
