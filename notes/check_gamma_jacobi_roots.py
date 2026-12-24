"""Direct coefficient identities for Jacobi columns with prescribed zeros."""
from math import comb,prod,gcd,lcm,isqrt
from fractions import Fraction as Q

def weights(n,j,roots):
    u=[1]
    for i,s in enumerate(sorted(roots),1):
        t=s-(n+1-j)
        v=[0]*(i+1)
        for r,x in enumerate(u):
            v[r]+=(r-t)*x
            v[r+1]+=(n-len(roots)+i+t-r)*x
        u=v
    return u

def check(n,j,roots):
    d=len(roots)
    u=weights(n,j,roots)
    assert sum(u)==prod(range(n-d+1,n+1))
    assert all((-1)**(d-r)*x>=0 for r,x in enumerate(u))
    for i in range(j+1):
        s=n+1-i
        value=sum(x*comb(j-r,i)*comb(n+j-r-i,j-r) for r,x in enumerate(u))
        num=comb(j,i)*comb(n+j-i,j)*sum(u)*prod(s-l for l in roots)
        assert value*prod(n+j-i-r for r in range(d))==num
        assert (value==0)==(s in roots)
    return gcd(*u)

def main():
    for n in range(10,81):
        for j in range(3,n):
            check(n,j,list(range(n+1-j,n+2,3)))
    for n in [127,257,511,1023,2047]:
        j=n//3
        roots=[s for s in range(n+1-j,n+2) if all(s%p for p in range(2,isqrt(s)+1))]
        g=check(n,j,roots)
        u=weights(n,j,roots)
        hs=[Q(0)]
        for k in range(1,n+1):
            hs.append(hs[-1]+Q(1,k))
        a=sum((hs[n]+hs[j-r])*x for r,x in enumerate(u))/g
        print(n,j,len(roots),g.bit_length(),sum(u).bit_length(),a.denominator.bit_length())

if __name__=="__main__":
    main()

