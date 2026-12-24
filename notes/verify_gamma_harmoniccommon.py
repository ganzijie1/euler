from fractions import Fraction as F
from math import prod,factorial,comb,lcm
from sympy import Matrix


def rows(g,primes):
    out={1:{}}
    def plus(b,t,r,c):
        a=F(r,t)
        out[b][a]=out[b].get(a,0)+F(c,t)
    plus(1,1,1,-1)
    for r in range(1,g+1):
        plus(1,g,r,1)
    for q in primes:
        out[q]={}
        for t,c in [(q,F(q*(2*q-1),(q-1)**2)),(q*q,-F(q*q,(q-1)**2))]:
            for u,w in [(t,-c),(g*t,c)]:
                for r in range(1,u+1):
                    if r%q:
                        plus(q,u,r,w)
    return out


def test(g,qs):
    R=rows(g,qs)
    roots=set().union(*(set(x) for x in R.values()))
    def value(b,j):
        return sum(u/(j+r) for r,u in R[b].items())
    def H(n,j):
        return sum(F(1,n*j+r) for r in range(1,n+1))
    for j in (5,17):
        def T(n):
            return H(g*n,j)-H(n,j)
        assert value(1,j)==T(1)
        for p in qs:
            assert value(p,j)==T(1)-F(p*p,(p-1)**2)*(T(1)-2*T(p)+T(p*p))
    for b in R:
        r=F(1,b)
        assert R[b][r] and all(R[t].get(r,0)==0 for t in R if t!=b)
        def A(j):
            return prod(x.denominator*j+x.numerator for x in roots-{r})
        c=b*A(-r)*R[b][r]
        h=len(roots)+2
        for i in (8,21):
            for t in R:
                y=sum((-1)**l*comb(h,l)*A(i+l)*value(t,i+l) for l in range(h+1))
                assert y==(c*b**h*factorial(h)/prod(b*(i+l)+1 for l in range(h+1)) if b==t else 0)
    assert Matrix([[value(b,j) for j in range(2,2+len(R))] for b in R]).det()
    print(g,qs,len(roots),'ok',flush=True)


if __name__=='__main__':
    test(5,[2,3])
    test(2,[3,5])
    test(3,[2,5])
