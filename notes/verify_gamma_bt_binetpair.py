from collections import Counter
from fractions import Fraction as F
from math import prod, comb, factorial, lcm


def parity(s):
    A = 8*s*s
    b = A+1
    nodes = []
    step = 1
    while len(nodes) < s+1:
        first = (A+2*step-1)//(2*step)
        first += (first+1) % 2
        nodes.extend(2*step*(first+2*i) for i in range(min(step, s+1-len(nodes))))
        step *= 2
    assert max(nodes) <= 2*A
    L = [prod(F(x*(y-b), b*(y-x)) for y in nodes if x != y) for x in nodes]
    B = lcm(*(z.denominator for z in L))
    assert B % 2
    v = {b:B, **{x:-int(B*z) for x,z in zip(nodes,L)}}
    for j in range(s+1):
        assert sum(F(c,n**j) for n,c in v.items()) == 0
    assert sum(n*c for n,c in v.items()) % 2


def shift(d, a, D):
    w = Counter()
    for j in range(D+1):
        i = a+j
        c = ((-1)**(D-j)*comb(D,j)*(i*(i+3))**d
             *prod(4*i+r for r in range(2,12)))
        for n,sign in [(2*i+6,1),(i+3,-1),(2*i,-1),(i,1)]:
            w[n] += sign*c
    H = [F(0)]
    for n in range(1,2*max(w)+1):
        H.append(H[-1]+F(1,n))
    def row(k):
        return sum(c*(H[k*n]-F(1,2*k*n)) for n,c in w.items())
    assert row(1) == 0
    assert row(2) == (F(11,16)**d*factorial(10)*(-4)**D*factorial(D)
                      /prod(4*(a+j)+1 for j in range(D+1)))
    assert row(2).denominator % 2 == 1
    assert row(2).numerator % 2 == sum(n*c for n,c in w.items()) % 2


if __name__ == "__main__":
    for n in range(2,42,2):
        parity(n)
    for d in (2,4,6,8):
        for a in (20,60,182):
            shift(d,a,3*d+15)
    print("20 dyadic interpolation and 12 shifted-column checks passed")
