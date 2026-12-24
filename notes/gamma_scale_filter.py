"""Cancel logarithms and initial power sums in Gaussian scale combinations."""
from math import factorial, isqrt
from flint import arb, ctx, fmpq_mat
from sympy import primerange
from gamma_paired_hankel import scaled_enclosure


def weights(k, depth):
    n = 2**k
    nodes = [n+2*i for i in range(depth+1)]
    matrix = fmpq_mat([[1]*len(nodes)]+[
        [(2**h-1)*x**h for x in nodes] for h in range(1, depth+1)])
    rhs = fmpq_mat([[-k]]+[[-n**h] for h in range(1, depth+1)])
    a = matrix.solve(rhs)
    out = {n: 1}
    for i, x in enumerate(nodes):
        out[x] = out.get(x, 0)-a[i, 0]
        out[2*x] = out.get(2*x, 0)+a[i, 0]
    assert sum(out.values()) == 1
    assert sum(a[i, 0] for i in range(depth+1)) == -k
    for h in range(1, depth+1):
        assert not sum(w*x**h for x, w in out.items())
    return out


def check(k, depth):
    n = 2**k
    weights_by_scale = weights(k, depth)
    value = radius = 0
    for x, w in weights_by_scale.items():
        a, r = scaled_enclosure(n, n, True, x, x//2, 3**(x//2))
        value += w*a
        radius += abs(w)*r
    assert abs(arb(value)-arb.const_euler()) < arb(radius)
    exponents = []
    for p in primerange(isqrt(3*n+2)+1, n+1):
        h = n//p
        if 2*n//p != 2*h or h > depth:
            continue
        if any(x*int(w.denom()) % p == 0 for x, w in weights_by_scale.items()):
            continue
        den = int(value.denom())
        loss = h+1
        while den%p == 0:
            den //= p
            loss -= 1
        assert loss >= 1
        exponents.append((p,h,loss))
    print(n, depth, arb(radius).str(6), int(value.denom()).bit_length(), exponents)


if __name__ == '__main__':
    with ctx.workprec(768):
        for k in (5, 6, 7):
            check(k, 3)
