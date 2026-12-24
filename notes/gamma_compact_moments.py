"""Exact checks for corrected beta moments and carry ranges."""
from fractions import Fraction as Q
from math import comb, isqrt, lcm, log
from sympy import primerange


def moments(n, s, r, c=None):
    if c is None:
        c = Q(1, 2*(s-1)**2)
    harmonic = Q(0)
    for j in range(n+1):
        bracket = 1+j*(harmonic-r)+(j+1+(j+s)*c)/(s-1)
        value = bracket/(s*comb(j+s, j))
        beta = Q(1, (s-1)*comb(j+s-1, j))
        u = harmonic+Q(1, s-1)-r
        assert value == beta*(Q(s*(j+1), j+s)*(u+Q(1, j+1))-u+c)
        yield value
        harmonic += Q(1, j+1)


def check(n, s, r):
    den = lcm(*(x.denominator for x in moments(n, s, r)))
    c = Q(1, 2*(s-1)**2)
    exceptions = 2*s*(s-1)*r.denominator*(1+r+c).numerator
    count = 0
    for p in primerange(isqrt(n+s)+1, n+s+1):
        if exceptions % p == 0:
            continue
        first = p-s%p
        if p <= n:
            exp = 1+int(p+first <= n)
        elif first in (n-1, n):
            continue
        else:
            exp = int(first <= n)
        assert den % p**exp == 0 and den % p**(exp+1), (n,s,p,exp)
        count += 1
    print(n,s,count,round(log(den)/n,5))


def check_roots():
    counts = [0, 0]
    for u in (2, 3, 5, 36, 97, 101*103, 2**24, 3**16):
        s = u+1
        at_zero = list(moments(12, s, Q(0)))
        at_one = list(moments(12, s, Q(1)))
        for a in range(6):
            for b in range(6):
                m = a+b
                weights = [(-1)**i*comb(b, i) for i in range(b+1)]
                total = sum(w*at_zero[a+i] for i,w in enumerate(weights))
                slope = sum(w*(at_zero[a+i]-at_one[a+i]) for i,w in enumerate(weights))
                assert bool(slope) == bool(u*a-b)
                if not slope:
                    continue
                root = total/slope
                c = Q(1, 2*u*u)
                harmonic = sum(Q(1,i) for i in range(1,a+1))+Q(1,u)-sum(Q(1,u+i) for i in range(b))
                assert root == harmonic+(s+c*(a+b+u+1))/(u*a-b)
                e = int(b == 0)
                ell = lcm(*range(1,m+2))
                # A is 1 or B(a+1,b), both with numerator one.
                assert root.denominator*ell**(2*(2+e)) >= u**(2+e)
                counts[e] += 1
    print("individual root checks", counts)


def recentred_pair(m):
    from flint import fmpq, fmpq_poly, fmpz_poly, arb, ctx
    u = (m-1).bit_length()+2
    s, width = u+1, m//3
    shift = fmpq(1,2*u)-sum(fmpq.bernoulli(2*j)/(2*j*u**(2*j)) for j in range(1,u))
    c = Q(2,4**u)
    base = list(moments(m,s,Q(0),c))
    slope = [a-b for a,b in zip(base,moments(m,s,Q(1),c))]
    assert slope[0] == 0 and base[0] > 0
    weights = fmpz_poly([1]*width)**6
    degree = 3*(width-1)
    pair = []
    for side in (-1,1):
        center = fmpq(1)+side*fmpq(2*isqrt(s),width)
        cosine = 1-2*center/s
        assert -1 < cosine < 1
        prev, cur = fmpq(1), cosine
        x = fmpq_poly([1,-2])
        last, now = fmpq_poly([1]), x
        p = fmpq_poly([weights[degree]])
        for j in range(1,degree+1):
            p += 2*weights[degree+j]*cur*now
            prev, cur = cur, 2*cosine*cur-prev
            last, now = now, 2*x*now-last
        def integrate(values):
            return sum(z*fmpq(v.numerator,v.denominator) for z,v in zip(p.coeffs(),values))
        b = integrate(slope)
        assert side*b > 0
        r = integrate(base)/b-shift
        pair.append((r,b))
        with ctx.workprec(128):
            err = side*(arb(r)-arb.const_euler())
            assert err > 0
            print(m,side,round(float(err),7),int(r.denom()).bit_length(),
                  int((err*r.denom()).log_base(2).floor().unique_fmpz()))
    gap = pair[1][0]-pair[0][0]
    for side,(r,b) in zip((-1,1),pair):
        left, right = sorted((r,r+side*gap))
        q = 1
        while (left*q).ceil() > (right*q).floor():
            q += 1
        target = fmpq((left*q).ceil(),q)
        extra = (target-r)*b/fmpq(base[0].numerator,base[0].denominator)
        assert extra >= 0 and left <= target <= right and target.denom() == q
        print("adjusted", m,side,target,"q times width",round(float(q*gap),6))


if __name__ == "__main__":
    check_roots()
    for s in (2, 100, 270, 500, 1000, 1300, 3000):
        check(1000,s,Q(3,5))
    for m in (96,192,384):
        recentred_pair(m)
