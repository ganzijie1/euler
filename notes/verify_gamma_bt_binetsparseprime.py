"""Exact nullspace checks of sparse dilation congruences."""
import sympy as s
from math import lcm
from functools import lru_cache


@lru_cache(None)
def h(n):
    return sum((s.Rational(1,j) for j in range(1,n+1)),s.S.Zero)-s.Rational(1,2*n)


def vp(t,p):
    if not t:
        return s.oo
    a,b = s.fraction(t)
    return s.multiplicity(p,a)-s.multiplicity(p,b)


def test(T,squares):
    primes = [p for p in s.primerange(2,max(T)+1) if any(p*n in T for n in T)]
    width = len(T)+len(primes)+2
    def row(j):
        return s.Matrix([[h(j*i) for i in range(1,width+1)]])
    def delta(n):
        return row(2*n)-row(n)
    def defect(p):
        return row(p*p)-2*row(p)+row(1)
    rows = [delta(n)-delta(min(T)) for n in sorted(T)[1:]]
    if squares:
        rows += [defect(p) for p in primes]
    count = 0
    for vec in s.Matrix.vstack(*rows).nullspace():
        w = vec*lcm(*(int(v.q) for v in vec))
        a = row(1).dot(w)
        assert a and all(row_i.dot(w)==0 for row_i in rows)
        for p in primes:
            r = sum(p*n in T for n in T)
            k = 2*r-int(s.integer_log(2*r,p)[0])-max(vp(4**i-1,p) for i in range(1,r+1))
            D = defect(p).dot(w)
            assert vp(p*p*D-(p-1)**2*a,p)>=k
            if squares:
                assert D==0 and vp(a,p)>=k
            if vp(a,p)<k:
                assert vp(D,p)==vp(a,p)-2
            count += 1
    print(sorted(T),squares,count)


if __name__=="__main__":
    for T in [set(range(1,7)),set(range(1,11)),{2,3,4,6,8,9,10,12,14}]:
        for squares in (False,True):
            test(T,squares)
