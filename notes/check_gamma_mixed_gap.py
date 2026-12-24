from fractions import Fraction as F
from math import comb, factorial
from sympy import primerange


def original(n):
    h = [F(0)]
    for i in range(1, n+1):
        h.append(h[-1]+F(1,i))
    w = [comb(n,j)**2*factorial(j) for j in range(n+1)]
    return sum(t*(2*h[n-j]-h[j]) for j,t in enumerate(w)),sum(w)


def check(limit):
    num,den = [F(0)],[1]
    for j in range(1,2*limit):
        num.append(2*j*num[-1]-(j-1)**2*num[j-2]+F(2,j)-1)
        den.append(2*j*den[-1]-(j-1)**2*den[j-2])
    hits = [[],[]]
    for p in primerange(3,limit):
        for n in range(p+1,2*p):
            r = n-p
            assert (num[n]-F(2*den[n],p)-num[r]-3*den[r]).numerator%p == 0
            for t in range(2):
                b = 2*den[n]-n*den[n-1] if t else den[n]
                if b%p:
                    continue
                a = 2*num[n]-n*num[n-1]-F(1,n) if t else num[n]
                ar = 2*num[r]-r*num[r-1]-F(1,r) if t else num[r]
                residue = a-F(2*b,p)-ar
                assert residue.denominator%p and residue.numerator%p==0
                if (a/b).denominator%p:
                    hits[t].append((p,r))
                    for j in (n-1,n):
                        assert original(j)==(num[j],den[j])
    print(hits)


if __name__ == '__main__':
    check(1100)
