from math import gcd
from fractions import Fraction


def norm(u,C,D):
    b,h=u
    return max(abs(b),abs(h),abs(b*C+h*D))


def exact_second(C,D):
    # Search the strip |b*C+h*D|<=T with h>=0.
    def independent(T):
        first=None
        for h in range(T+1):
            lo=max(-T,-((T+h*D)//C))
            hi=min(T,(T-h*D)//C)
            for b in range(lo,hi+1):
                if b==h==0:
                    continue
                if first is None:
                    first=(b,h)
                elif first[0]*h!=first[1]*b:
                    return True
        return False
    low,high=0,max(C,D)
    while low+1<high:
        mid=(low+high)//2
        if independent(mid):
            high=mid
        else:
            low=mid
    return high


def verify(a,q,N):
    x=Fraction(a,q)+Fraction(1,N**3)
    C,D=[int(x**j*N+Fraction(1,2)) for j in (1,2)]
    E=q*D-a*C
    opt=Fraction(C,q+abs(E))
    h0=pow(a,-1,q)
    target=-opt*((E>0)-(E<0))
    h=h0+q*round((target-h0)/q)
    b=(1-a*h)//q
    assert q*b+a*h==1
    bound=max(norm((b,h),C,D),norm((-a,q),C,D))
    actual=exact_second(C,D)
    assert opt<=actual<=bound<=opt+q
    return E,actual-opt


if __name__=='__main__':
    tests=[verify(a,q,N) for q in range(2,14) for a in range(1,q) if gcd(a,q)==1
           for N in (10007,15551,20000,30031)]
    print(len(tests),min(e for e,g in tests),max(e for e,g in tests),max(g for e,g in tests))
