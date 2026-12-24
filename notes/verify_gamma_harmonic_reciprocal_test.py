"""Exact harmonic tests. Distances are compared after raising to the tenth power."""
from flint import fmpq


def coefficients(p,l):
    M=p**l
    def h(j):
        return fmpq.harmonic(j)-fmpq(1,2*j)
    first=h(M)
    slope=h(p*M)-first
    return first-l*slope,slope


def test(p,limit):
    cache={}
    rows=[]
    for n in range(8,limit+1):
        l=0
        while p**l<n*n:
            l+=1
        if l not in cache:
            cache[l]=coefficients(p,l)
        g,a=cache[l]
        scale=2**72
        G,A=int(g.p*scale//g.q),int(a.p*scale//a.q)
        def proximity(m,s):
            r=(m*G+n*A-s*(scale//n))%scale
            return min(r,scale-r)
        best,m,s=min((proximity(m,s),m,s) for m in range(-n,n+1) if m for s in (-1,1))
        if (best+2*n+1)**10*n**11>=scale**10:
            assert max(0,best-2*n-1)**10*n**11>=scale**10
            continue
        val=m*g+n*a-fmpq(s,n)
        k=(2*val.p+val.q)//(2*val.q)
        err=abs(val-k)
        assert err.p**10*n**11<err.q**10
        rows.append((n,m,s,int(k),float(err)))
    print(p,len(rows),rows[-2:])


for p in [2,3]:
    test(p,128)
