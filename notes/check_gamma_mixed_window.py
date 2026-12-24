"""Decide the small-root-product test by continued fractions."""
from flint import fmpq
from math import isqrt


def candidates(lo,hi,limit):
    x,y=map(int,((lo+hi).p,2*(lo+hi).q))
    a,b,c,d=0,1,1,0
    assert (hi-lo)*limit**2<1
    while y:
        q,r=divmod(x,y)
        a,b,c,d=c,d,q*c+a,q*d+b
        if d>limit:
            return []
        if lo<fmpq(c,d)<hi:
            return [(c,d)]
        x,y=y,r
    return []


def test():
    prev=[]
    H=fmpq(0)
    values=[]
    for j in range(1,65537):
        H+=fmpq(1,j)
        if j&(j-1)==0:
            values.append(H-fmpq(1,2*j))
    for k in range(1,len(values)-2):
        n=1<<k
        a,b,c=values[k:k+3]
        D=a-2*b+c
        lo=(1+k)*a-k*b-fmpq(16+12*k,9)*D
        hi=lo-k*D/(18*n*n)
        bound=isqrt(64*n**4//k)
        found=candidates(lo,hi,bound)
        if k<=4:
            direct=set()
            for den in range(1,bound+1):
                u=int((lo*den).floor())+1
                z=fmpq(u,den)
                if z<hi:
                    direct.add((int(z.p),int(z.q)))
            assert direct==set(found)
        if prev and found:
            assert found==prev
        print(k,bound,found,flush=True)
        prev=found


if __name__=='__main__':
    test()
