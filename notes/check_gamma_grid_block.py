"""Direct exact checks of the harmonic grid congruence."""
from fractions import Fraction as F
from math import comb, isqrt, factorial


def harmonic(n):
    h = [F(0)]
    for j in range(1, n+1):
        h.append(h[-1]+F(1,j))
    return h


def residue(a):
    h = harmonic(a*a)
    c = [(-1)**u*comb(2*a,a-u) for u in range(a+1)]
    return sum(c[u]*c[v]*(4*h[u*v]-F(2+(u==v),u*v))
               for u in range(1,a+1) for v in range(1,a+1))


def test_full(p, k, a):
    n = a*p**k+1
    w = [(-1)**(n-i)*comb(2*n,n-i)*i**(2*n) for i in range(n+1)]
    d = factorial(2*n)//2
    coeff = [0]*(n*n+1)
    for i in range(1,n+1):
        coeff[i] += 2*w[i]*d
        for j in range(1,n+1):
            coeff[i*j] -= w[i]*w[j]
    tail = 0
    for i in range(n*n,0,-1):
        tail += coeff[i]
        coeff[i] = 2*tail-coeff[i]
    def block(l,r):
        if r-l==1:
            return coeff[l],l
        mid=(l+r)//2
        x,y=block(l,mid)
        z,t=block(mid,r)
        return x*t+y*z,y*t
    x,y=block(1,n*n+1)
    num=F(x,2*y)
    diff = num*p**(2*k)+residue(a)
    assert diff.numerator % p == 0
    den = (num/d**2).denominator
    if residue(a).numerator % p:
        v = 4*a*(p**k-1)//(p-1)+2*k
        assert den % p**v == 0 and den % p**(v+1)


def test_mod(p,k,a,r):
    m = p**k
    n = a*m+1
    w = {}
    choose = 1
    for i in range(n,0,-1):
        value = (-1)**(n-i)*choose*pow(i,2*n,p) % p
        if value:
            w[i] = value
        choose = choose*(n+i)//(n-i+1)
    h = [0]
    for j in range(1,a*a+1):
        h.append((h[-1]+pow(j,-1,p))%p)
    total = sum(u*v*h[i*j//(m*m)] for i,u in w.items() for j,v in w.items())
    assert (total*r.denominator-r.numerator) % p == 0, (p,k,a)


if __name__ == "__main__":
    for p,k,a in [(17,1,1),(19,1,1),(37,1,2),(41,1,2),(67,1,3),(17,2,1)]:
        test_full(p,k,a)
    print("6 full rational checks passed")
    count = 0
    for a in range(1,21):
        r = residue(a)
        assert (r>0 if a==1 else r<0)
        for p in range(4*(a+1)**2+1,600):
            if any(p%i==0 for i in range(2,isqrt(p)+1)):
                continue
            for k in (1,2,3):
                if a*p**k < 6000:
                    test_mod(p,k,a,r)
                    count += 1
    print(count, "modular checks passed")
