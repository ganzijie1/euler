"""Exact threshold tests with a nearest-integer search over two rational progressions."""
from functools import cache
from flint import fmpq


@cache
def coefficients(d):
    l=(d-1).bit_length()
    M=2**l
    def h(x):
        return fmpq.harmonic(x)-fmpq(1,2*x)+sum(
            fmpq.bernoulli(2*j)/(2*j*x**(2*j)) for j in range(1,d))
    a=h(2*M)-h(M)
    return a,h(M)-l*a


def check(n):
    a,g=coefficients((n-1).bit_length())
    scale=2**96
    best=scale
    for j in (1,2):
        d=g**j
        u=int((n*a).p*scale//(n*a).q)
        v=int(d.p*scale//d.q)
        err,m,s=min((abs(((u+m*v-s*(scale//n)+scale//2)%scale)-scale//2),m,s)
                    for m in range(-n,n+1) if m for s in (-1,1))
        if err<best:
            best=err
            witness=m,j,s
    m,j,s=witness
    x=n*a+m*g**j-fmpq(s,n)
    k=(2*x.p+x.q)//(2*x.q)
    y=abs(x-k)
    ok=y.p**16*n**19<y.q**16
    if not ok:
        assert max(0,best-n-2)**16*n**19>=scale**16
    return ok,(n,m,j,s,int(k),float(y))


if __name__ == '__main__':
    hits=[]
    for n in range(8,1025):
        ok,data=check(n)
        if ok:
            hits.append(data)
    print('hits',len(hits),'of',1017,'last',hits[-1])
    for n in (2048,4096,8192,16384,32768,65536):
        print(check(n))
