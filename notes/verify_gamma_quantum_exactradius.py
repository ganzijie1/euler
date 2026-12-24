"""Compare exact rational convolutions at successive powers of p."""
from fractions import Fraction as Q


def vp(x, p):
    if not x:
        return float("inf")
    if isinstance(x, Q):
        return vp(x.numerator, p)-vp(x.denominator, p)
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def check(p, h):
    dmax = (p**h-1)//2
    limit = p*(dmax+1)-1
    harmonics = [Q(0)]
    facts = [1]
    for i in range(1, limit+1):
        facts.append(i*facts[-1])
        harmonics.append(harmonics[-1]+Q(1,i))

    def pair(n):
        a = b = 0
        for j in range(n//p+1):
            m = n-p*j
            w, rem = divmod(facts[n], facts[m]*p**j*facts[j])
            assert not rem
            a += (p-1)*w*w
            b += 2*w*w*(p*harmonics[m]-harmonics[j])
        return a,b

    a0,b0 = pair(p*dmax)
    assert vp(a0,p) == 0
    # X = pi^2 t^2, Y = X^p/p^2. Solve the four equations in X.
    A,B,C,D = [Q(1)],[Q(0)],[-(p-1)*b0/(p*a0)],[Q(1,p)]
    for i in range(1,p*dmax+1):
        old_a = A[i-p] if i >= p else Q(0)
        old_c = C[i-p] if i >= p else Q(0)
        B.append((-D[i-1]+old_a/p)/i)
        A.append((-C[i-1]+p*B[i])/i)
        D.append((-B[i]+old_c/p)/i)
        C.append((-A[i]+p*D[i])/i)
    assert C[-1] == 0
    w = (p-2-Q(1,p-1))/p
    hits = count = 0
    for d in range(dmax):
        bound = 2*vp(facts[d],p)+w*(2*d+1)+Q(1,p-1)
        for r in range(p):
            a,b = pair(p*d+r)
            n = p*d+r
            assert C[n]*p*facts[n]**2*a0 == b*a0-a*b0
            val = vp(b*a0-a*b0,p)
            assert val >= bound, (p,d,r,val,bound)
            sharp = any(2*d+1 == p**i for i in range(1,h))
            assert (val == bound) == sharp, (p,d,r,val,bound)
            if sharp:
                assert vp(a,p) == 0
                j = next(i for i in range(1,h) if 2*d+1 == p**i)
                assert val == (p-1)*p**(j-1)-j
                hits += 1
            count += 1
    print(p,h,count,hits)


if __name__ == "__main__":
    for args in [(5,3),(7,2),(11,2),(13,2)]:
        check(*args)
