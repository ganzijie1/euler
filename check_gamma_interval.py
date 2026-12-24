"""Check short harmonic denominators by direct sums and prime multiplicities."""
from math import isqrt,log
from flint import fmpz, fmpq


def data(a,n):
    p = fmpz(1)
    s = fmpz(0)
    for j in range(a+1,a+n+1):
        s,p = s*j+p,p*j
    d = p//p.gcd(s)
    if n<=100:
        assert d==sum(fmpq(1,j) for j in range(a+1,a+n+1)).q
    dup = fmpz(1)
    loss = fmpz(1)
    for l in range(2,n+1):
        if not fmpz(l).is_prime():
            continue
        h = l
        while h<=n:
            dup *= fmpz(l)**((a+n)//h-a//h-1)
            h *= l
        if (a+n)//h != a//h:
            continue
        h //= l
        left,right = a//h,(a+n)//h
        if l>isqrt(n):
            assert h==l
            r = right-left
            assert 1<=r<l
            if sum(pow(i,-1,l) for i in range(left+1,right+1))%l==0:
                loss *= l
        else:
            while h>1 and d%h:
                loss *= l
                h //= l
    assert p==d*dup*loss
    return log(int(d))/n-log(a/n)-1,log(int(loss))


if __name__=='__main__':
    for n in range(2,101):
        for a in (n*n,2*n*n,3*n*n+n//2):
            data(a,n)
    for n in (100,300,1000,3000,10000):
        print(n,data(n*n,n))
