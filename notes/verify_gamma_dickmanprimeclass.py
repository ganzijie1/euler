"""Enumerate both choices in each complementary pair, then test logarithmic positivity."""
from itertools import product


def coefficients(f, n):
    b = [0]
    for j in range(1,n+1):
        b.append(j*f[j]-sum(b[i]*f[j-i] for i in range(1,j)))
    return b


def check(d, p):
    D = 2*d-1
    count = 0
    for bits in product((0,1), repeat=d-1):
        lower = (1,)+bits
        support = lower+tuple(1-i for i in reversed(lower))
        gaps = 0
        f = []
        for s in support:
            f.append(s*p**gaps)
            gaps += 1-s
        f += [p**d]*5
        b = coefficients(f,2*d+3)
        if min(b[:2*d+2])<0:
            continue
        count += 1
        assert all(f[j]==(p**(j//2) if j%2==0 else 0) for j in range(2*d))
        assert next(j for j,v in enumerate(b) if v<0)==(5 if (p,d)==(2,1) else 2*d+2)
    assert count==1
    return 2**(d-1)


if __name__=='__main__':
    for p in (2,3,5,7):
        print(p, sum(check(d,p) for d in range(1,13)))
