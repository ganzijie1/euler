from flint import fmpz_poly
from fractions import Fraction
from math import comb


def order(v,p):
    v=abs(int(v))
    assert v
    n=0
    while v%p==0:
        v//=p
        n+=1
    return n


def verify(p,r,N,b):
    # Reduce powers of the primitive p^(r+1)-th root via its cyclotomic equation.
    n=p**r
    e=n*(p-1)
    T=fmpz_poly([1,1])
    cols=[[0]*e for _ in range(2)]
    eta={1:[(1,0)],2:[(1,0),(-1,0)],3:[(1,0),(0,1),(-1,-1)]}[N]
    if N==3:
        assert p%3==2
    for j in range(p*p+1):
        for coord,w in enumerate(eta[j%N]):
            u=(-1)**j*comb(p*p,j)*w
            for a,s in [(1+b*n,1),(1,-1)]:
                i=a*j%(p*n)
                if i<e:
                    cols[coord][i]+=u*s
                else:
                    for l in range(p-1):
                        cols[coord][i-e+l*n]-=u*s
    val=min(Fraction(i,e)+order(c,p) for col in cols
            for i,c in enumerate(fmpz_poly(col)(T).coeffs()) if c)
    val-=2+Fraction(p*p if N==1 else 0,e)
    expected=Fraction(1,p-1)+Fraction({1:-p,2:1,3:0}[N],e)
    assert val==expected,(p,r,N,b,val,expected)


if __name__=='__main__':
    count=0
    for p in (5,7,11):
        for r in (1,2,3):
            for N in ([1,2,3] if p%3==2 else [1,2]):
                for b in (1,2,p-1):
                    verify(p,r,N,b)
                    count+=1
    print(count)
