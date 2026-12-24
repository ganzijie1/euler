from fractions import Fraction as F
from math import comb


def valuation(q):
    if not q:
        return 10**9
    a,b=q.as_integer_ratio()
    return (a&-a).bit_length()-(b&-b).bit_length()


def inverse(c,n):
    y=[F(1)]
    for j in range(1,n+1):
        y.append(-sum(c[l]*y[j-l] for l in range(1,min(len(c),j+1))))
    return y


def check(n):
    inv=inverse([F(1,j+1) for j in range(n+1)],n)
    assert all(valuation(v)==-j for j,v in enumerate(inv))
    for s in range(1,7):
        m=2**s
        b=[F((-1)**j*comb(m,j+1),m) for j in range(m)]
        v=inverse(b,n)
        e=[valuation(inv[j]-v[j]) for j in range(1,n+1)]
        assert all(m*x>=m*(s-1)-(j-1) for j,x in enumerate(e,1))
        # Multiplication by this polynomial removes the first s layers.
        w=[sum(b[l]*inv[j-l] for l in range(min(m,j+1))) for j in range(1,n+1)]
        assert all(m*valuation(a)>=-j for j,a in enumerate(w,1))
        print(m,min(e),min(map(valuation,w)),flush=True)


if __name__=='__main__':
    check(256)
