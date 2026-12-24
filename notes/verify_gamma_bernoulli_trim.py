from flint import fmpq, fmpz_mat
from math import gcd, lcm, log


def best_product(z, y, span):
    z = z % y
    rem, denom = y, 0
    r, b = z, 1
    best, mass = max(span, min(z, y-z)), 1
    while b*b*span < best:
        score = b*max(b*span, r)
        if score < best:
            best, mass = score, b
        if not r:
            break
        q, nxt = divmod(rem, r)
        rem, r = r, nxt
        denom, b = b, q*b+denom
    return fmpq(best, span), mass


def min_projected(u, exponent, s):
    b = exponent[-1]
    scaled = [x << (b-e) for x, e in zip(u, exponent)]
    g = gcd(*(x-scaled[0] for x in scaled))
    t = [(x-scaled[0])//g for x in scaled]
    left, right = min(t), max(t)
    modulus = 1 << (b-s)
    residue = -scaled[0]*pow(g, -1, modulus) % modulus
    v = (right-residue, residue-left)
    w = (-modulus, modulus)
    def norm(x):
        return x[0]**2+x[1]**2
    while True:
        if norm(v) > norm(w):
            v, w = w, v
        dot = v[0]*w[0]+v[1]*w[1]
        if 2*abs(dot) <= norm(v):
            break
        a = (2*dot+norm(v))//(2*norm(v))
        w = (w[0]-a*v[0], w[1]-a*v[1])
    assert abs(v[0]*w[1]-v[1]*w[0]) == modulus*(right-left)
    pool = [v, w, (w[0]+v[0], w[1]+v[1]), (w[0]-v[0], w[1]-v[1])]
    opt = min(abs(x)+abs(y) for x,y in pool if x+y)
    product, mass = best_product(right+left-2*residue, 2*modulus, right-left)
    assert product <= fmpq(opt, right-left)**2
    return fmpq(opt, right-left), product, mass


def v2(a):
    return (a & -a).bit_length()-1


def case(N, m, width, s):
    lo, hi = N-width, N+width
    cur = sum(fmpq(1, j) for j in range(1, m+1))-fmpq(1, 2*m)
    summands = []
    for i in range(1, hi+1):
        cur += fmpq.bernoulli(2*i)/(2*i*m**(2*i))
        if i >= lo:
            assert v2(int(cur.q)) == 2*i*v2(m)+2+v2(i)
            summands.append(cur)
    dim = len(summands)
    exponent = [v2(int(x.q)) for x in summands]
    D = lcm(*(int(x.q) >> e for x, e in zip(summands, exponent)))
    u = [int(x*D*2**e) for x, e in zip(summands, exponent)]
    steps = [2**(v-w) for v, w in zip(exponent, [s]+exponent)]
    basis = []
    for j in range(dim):
        row = [0]*dim
        row[j] = steps[j]
        carry = u[j]
        for i in reversed(range(j)):
            modulus = steps[i]
            x = (-carry*pow(u[i], -1, modulus)) % modulus
            row[i] = x-modulus if 2*x > modulus else x
            carry, rem = divmod(carry+u[i]*row[i], modulus)
            assert rem == 0
        basis.append(row)
    M = fmpz_mat(basis)
    assert M.det() == 2**(exponent[-1]-s)
    R = M.lll()
    costs, zero = [], 0
    for row in R.tolist():
        val = sum(a*x for a, x in zip(row, summands))
        assert v2(int(val.q)) <= s
        if sum(row):
            costs.append(log(int(sum(abs(x) for x in row)))/N)
        elif not val:
            zero += 1
    low, product, mass = min_projected(u, exponent, s)
    lower = (log(int(low.p))-log(int(low.q)))/N
    opt = (log(int(product.p))-log(int(product.q)))/N
    assert lower <= min(costs)+1e-10
    print(N, m, width, s, zero, round(lower, 5), round(min(costs), 5),
          round(opt, 5), round(log(mass)/N, 5), flush=True)


if __name__ == "__main__":
    for y in range(1, 65):
        for z in range(y):
            for span in (1, 3, 8, 25):
                v, b = best_product(z, y, span)
                assert v*span == min(i*max(i*span, min(i*z%y, -i*z%y))
                                     for i in range(1, y+1))
    for N in (16, 32, 64, 128, 256):
        for m in (N, 2*N):
            case(N, m, int(N**0.5), 0)
