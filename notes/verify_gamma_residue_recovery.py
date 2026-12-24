"""Verify the exact recovery formula by direct Ramanujan sums."""
from random import Random


def trace(p,j,k):
    q=p**(j-1)
    return (p*q if k%(p*q)==0 else 0)-(q if k%q==0 else 0)


def check(p,m,n,coeffs):
    q=p**(m-1)
    result=0
    for j in range(m,n+1):
        t=sum(c*sum(trace(p,j,a-i) for i in range(q)) for a,c in coeffs.items())
        assert t%(p**(j-1))==0
        result-=t//q
    assert (result-sum(coeffs.values()))%(p**(n-m+1))==0


if __name__=='__main__':
    rng=Random(1729)
    count=0
    for p in (2,3,5,7):
        for m in range(1,5):
            for n in range(m,m+6):
                for coeffs in ({1:1},{0:1},{p**n+2:3,p**(m-1):-1},
                               {rng.randrange(-200,200):rng.randrange(-100,100) for _ in range(40)}):
                    check(p,m,n,coeffs)
                    count+=1
    print(count,'exact recoveries passed')
