"""Check rational local lifts by exact arithmetic."""
from collections import Counter
from math import isqrt, comb
from sympy import factorint
from flint import fmpq as Q, fmpq_mat


def shift(c, d, scale=1):
    for s, x in d.items():
        c[s] += scale*x


def block(b):
    u = isqrt(b)+1
    t = 1 << (u-1).bit_length()
    c = Counter({u*u: 1})
    for d in range(u, 2*u):
        x = b//d+1
        a = 2*(int(d < t)-(t.bit_length()-1))
        c[(d+1)*x] += a
        c[d*x] -= a
    assert min(c)>b and max(c)<=b+4*u
    return c


def check(p,h):
    r = 4*(isqrt(2*p)+1)
    n = 2*p+r
    assert p>max(10*h,r+h)
    H = [Q(0)]
    for j in range(1,n+1):
        H.append(H[-1]+Q(1,j))
    fixes = []
    for i in range(h):
        s = (p if i%2 else 2*p)-i
        fixes.append({s:p, s//2:-p, 4*h:-p, 2*h:p})
    def moment(c,i):
        return sum(Q(x)/(s+i) for s,x in c.items())
    mat = fmpq_mat([[moment(c,i) for c in fixes] for i in range(h)])
    assert mat.det().p%p and mat.det().q%p
    cols = []
    for j in (1,2):
        c = block(j*p)
        y = mat.solve(fmpq_mat([[moment(c,i)] for i in range(h)]))
        for i,d in enumerate(fixes):
            shift(c,d,-y[i,0])
        assert all(moment(c,i)==0 for i in range(h))
        logs = Counter()
        for s,x in c.items():
            assert h+1<=s<=n+1
            assert (Q(x)/comb(n,s-1)).q%p
            shift(logs,factorint(s),x)
        assert not any(logs.values()) and sum(c.values())==1
        a = sum(Q(x)*H[s-1] for s,x in c.items())
        assert (a-H[j]/p).q%p
        cols.append(a)
    assert ((cols[1]-cols[0])*p).p%p


if __name__ == '__main__':
    for p in [101,211,401,1009]:
        for h in [1,3,6,9]:
            check(p,h)
    print('16 local bases verified')
