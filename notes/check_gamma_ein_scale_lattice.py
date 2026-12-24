"""Exact integral normalization from a reduced column lattice."""
from math import comb, prod, isqrt
from sympy import Matrix, factorint, primerange
from sympy.matrices.normalforms import hermite_normal_form


def normalization(d,M):
    columns=[]
    for n in range(1,M+1):
        fac=factorint(n)
        if fac=={n:1}:
            continue
        columns.append([comb(n,r)-sum(e*comb(p,r) for p,e in fac.items())
                        for r in range(d)])
    mat=Matrix(columns).T
    prefix=mat[:,:min(3*d,mat.cols)]
    pivots=prefix.rref()[1]
    if len(pivots)!=d:
        return None
    bound=abs(prefix[:,list(pivots)].det(method="domain-ge"))
    h=hermite_normal_form(mat,D=bound)
    if h.cols!=d:
        return None
    return int(h[0,0])


def mass(d,M):
    result=1
    for p in primerange(2,d+1):
        P=p
        while P*p<=M:
            P*=p
        result*=p**max(0,(d-P//p)//(P-P//p))
    return result


def test_periods():
    count=0
    for p in primerange(2,32):
        P=p
        while P<=500:
            def v(i):
                return 1+v(i//p) if i%p==0 else 0
            g=list(map(v,range(1,P+1)))
            for d in range(1,3*P+1):
                g=[y-x for x,y in zip(g,g[1:]+g[:1])]
                s=max(0,(d-P//p)//(P-P//p))
                assert min(v(abs(x)) for x in g if x)==s
                count+=1
            P*=p
    print(count, "periodic valuation checks")


if __name__=="__main__":
    count=0
    for d in range(2,19):
        primes=list(primerange(1,d+1))
        lo=max(3,(2*d+2)//3)*d
        for M in sorted({lo,lo+1,d*d,*[k for p in primes for k in (p*p-1,p*p)]}):
            if M<lo:
                continue
            value=normalization(d,M)
            expected=prod(p for p in primes if p>isqrt(M))
            assert value==expected,(d,M,value,expected)
            count+=1
    print(count, "normalizations checked")
    test_periods()
    for d in range(16,41,4):
        for m in (3,4,5):
            assert normalization(d,d*m)==mass(d,d*m)
    print("21 finite cases in a shorter range checked")
    for d,M,q in [(4,8,7),(12,24,23)]:
        assert normalization(d,M)==q*mass(d,M)
    print("two exceptions outside the asymptotic hypotheses checked")
