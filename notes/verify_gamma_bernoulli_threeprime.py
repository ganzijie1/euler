from collections import Counter
from fractions import Fraction as F
from math import gcd


def add(out,v,k):
    for x,c in v.items():
        out[x]+=c*k


def ordinary(z):
    for p,den in ((2,1),(3,2),(5,24)):
        i=z%p
        if not i:
            continue
        a=z-i
        v=Counter({a//p+1:2*den,a//p:-2*den,a+p:-2*den,a:2*den})
        for j in range(1,p):
            if j!=i:
                d,u=ordinary(a+j)
                assert den%d==0
                add(v,u,-j*(p-j)*(den//d))
        t=i*(p-i)
        assert all(c%t==0 for c in v.values())
        return den,Counter({x:c//t for x,c in v.items()})
    raise ValueError(z)


def tree(z,p,X):
    if z%30:
        den,row=ordinary(z)
        return 1,Counter({x:c*(24//den) for x,c in row.items()})
    b=1
    while b*z<p*X:
        b*=3 if p==2 else 2
    M,row=tree(b*z//p,p,X)
    out=Counter()
    add(out,row,b*b)
    for h in range(1,max(p,b)):
        coeff=p*p*b*max(b-h,0)-b*b*p*max(p-h,0)
        for j in (-h,h):
            den,r=ordinary(b*z+j)
            add(out,r,M*coeff*(24//den))
    return M*p*p,out


def check(z,p,X):
    M,row=tree(z,p,X)
    assert sum(row.values())==0
    # Modular-free evaluation using prime exponents and summation by parts.
    e=Counter()
    for n,c in row.items():
        i=2
        while i*i<=n:
            while n%i==0:
                e[i]+=c
                n//=i
            i+=1
        if n>1:
            e[n]+=c
    assert not any(e.values())
    t=F(0)
    s=0
    last=0
    for n in sorted(row):
        if s:
            for j in range(last,n):
                t-=s*(F(1,2*j)+F(1,2*j+2))
        s+=row[n]
        last=n
    assert t==F(48*M,(z-1)*z*(z+1))
    return M


if __name__=='__main__':
    centers=list(range(1000,4000))+[30*2**16,30*3**10,30*5**7,30**5]
    for z in centers:
        powers=[check(z,p,1000) for p in (2,3,5)]
        assert gcd(*powers)==1
    print(len(centers),'centers verified in all three directions')
