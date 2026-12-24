"""Certify the minimum-residual numerator parity for shifted gamma."""
from flint import arb, ctx


def winner(x, scale, cap):
    # Neighboring columns straddle x/scale; batch the mediant steps.
    a, b, c, d = 0, 1, 2, 1
    if x < scale:
        c = 1
    else:
        a = 1
    l, r = b*x-a*scale, c*scale-d*x
    while b+d <= cap and min(l, r) > 0:
        if l >= r:
            k = min(l//r, (cap-b)//d)
            a, b, l = a+k*c, b+k*d, l-k*r
        else:
            k = min(r//l, (cap-d)//b)
            c, d, r = c+k*a, d+k*b, r-k*l
    assert b*c-a*d == 1
    # Reject endpoints and ties, including a mediant inside the cell.
    if not l or r <= d or l == r or l < r <= l+b+d:
        return None
    return (a,b) if l < r else (c,d)


def scan(limit, width=96):
    bits = 3*limit//4+width
    with ctx.workprec(bits+80):
        v = arb.const_euler()*(1 << bits)
        z = int(v.floor().unique_fmpz())
    data = z.to_bytes((bits+7)//8, "little")
    scale = 1 << width
    odd = run = longest = 0
    unknown = []
    for j in range(1,limit+1):
        a = 3*j//4
        i, offset = divmod(bits-width-a,8)
        x = (int.from_bytes(data[i:i+width//8+2], "little") >> offset) % (2*scale)
        pair = winner(x,scale,j-a)
        if pair is None:
            unknown.append(j)
            run = 0
        elif pair[0] % 2:
            odd += 1
            run = 0
        else:
            run += 1
            longest = max(longest, run)
    return odd, longest, unknown


if __name__ == "__main__":
    print(scan(1_000_000))
