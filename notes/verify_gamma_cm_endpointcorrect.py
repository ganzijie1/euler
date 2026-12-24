from fractions import Fraction as Q
from math import gcd,comb,lcm
from collections import defaultdict

def v2(n):
    return (n&-n).bit_length()-1

def test(H):
    den=lcm(*range(1,5*H+1))
    y=Q(den//(3*H**2)+1,den)
    a=defaultdict(int)
    def D(n):
        return Q(1,2*n*(2*n+1))
    def diff(n,k,weighted=False):
        return sum((-1)**j*comb(k,j)*D(n+j)*(2*(n+j) if weighted else 1)
                   for j in range(k+1))
    def apply(n,k,c,weighted=False):
        for j in range(k+1):
            a[n+j]+=c*(-1)**j*comb(k,j)*(2*(n+j) if weighted else 1)
        return c*diff(n,k,weighted)
    z=y
    for k in [0,1]:
        z-=apply(2*H,k,round(z/diff(2*H,k)))
    e=max(4,v2(z.denominator))
    n=((2*H+(1<<e)-1)>>e)<<e
    d=diff(n,4)
    r=v2(d.denominator)
    assert r>=e
    t=z/d
    b=int(t.numerator)*pow(t.denominator,-1,1<<(r+7))%(1<<(r+7))
    z-=apply(n,4,b)
    assert z.denominator%2 and z.numerator%128==0
    factors=[]
    unit=diff(2*H,4,True)
    for i in range(2*H+1,200*H):
        if (z/unit).denominator==1:
            break
        x=diff(i,4,True)
        t=x/unit
        factors.append((i,t.numerator,t.denominator))
        unit/=t.denominator
    assert (z/unit).denominator==1
    c=int(z/unit)
    last=0
    for i,u,v in reversed(factors):
        assert v<=2*i+9
        mult=(c*pow(u,-1,v))%v
        apply(i,4,mult,True)
        c=(c-mult*u)//v
        last+=abs(mult)
    apply(2*H,4,c,True)
    assert sum(num*D(i) for i,num in a.items())==y
    pol=defaultdict(int)
    for i,num in a.items():
        for j,sgn in [(i,1),(i+1,-1),(2*i,-1),(2*i+2,1)]:
            pol[j]+=sgn*num
    h=Q(0)
    mass=Q(0)
    for i in range(1,max(pol)+1):
        mass-=h*pol.get(i,0)
        h+=Q(1,i)
    assert mass==y and sum(pol.values())==0
    print(H,den.bit_length(),max(pol),b,abs(c)+last)
if __name__=='__main__':
    for H in [16,32,64,128,256]:
        test(H)
