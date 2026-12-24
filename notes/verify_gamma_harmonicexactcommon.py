from fractions import Fraction as F
from math import comb, factorial
from sympy import primerange

def val(n,p):
    assert n
    i = 0
    while n%p==0:
        n //= p
        i += 1
    return i

def check(q,h,J):
    e = h-2+val(factorial(h-1),q)
    m = q**(e+2)
    def L(x):
        # odd-to-q terms only
        return sum(pow(i,-1,m) for i in range(1,q*x) if i%q)%m
    # combine before evaluation
    def term(j):
        return ((2*q-1)*L(j)-(3*q-1)*L(j*q)+q*L(j*q*q))%m
    z = sum((-1)**i*comb(h,i)*term(J+i) for i in range(h+1))%m
    assert z%q**(e+1)==0
    if h%(q-1)==0:
        assert z!=0

def poles(q):
    def row(m):
        f = {}
        for d,sgn in [(m,-1),(2*m,1)]:
            for r in range(1,d+1):
                t = F(r,d)
                f[t] = f.get(t,0)+F(sgn,d)
        return f
    g = {}
    for m,x in [(q,2),(q*q,-1),(1,F(1-2*q,q*q))]:
        for a,t in row(m).items():
            g[a] = g.get(a,0)+t*x
    assert g[F(1,q*q)]==F(1,2*q*q)
    return {a:t for a,t in g.items() if t}

qs = [3,5,7,11]
rows = {q:poles(q) for q in qs}
for q in qs:
    assert all(F(1,q*q) not in rows[r] for r in qs if r!=q)
    for h in [q-2,q-1,q,2*(q-1),3*(q-1)]:
        check(q,h,2)
print('20 local differences')
for p in primerange(2,40):
    for q in qs:
        if p==q: continue
        H = 11
        a = 25
        j = (-pow(q*q,-1,p**(a+1))+p**a)%p**(a+1)
        for r in qs:
            if r==p: continue
            total = F(0)
            for i in range(H+1):
                n = j+i
                v = sum(c/(n+t) for t,c in rows[r].items())
                total += (-1)**i*comb(H,i)*(2*n+1)*(2*n+2)*v
            k = val(total.numerator,p)-val(total.denominator,p)
            b = val((q*q-2)*(q*q-1),p)
            assert (k==b-a) if r==q else (k>b-a)
print('residue separation passed')
