from fractions import Fraction as Q
from collections import Counter
from sympy import factorint,primerange
from math import prod,gcd
from functools import lru_cache
from flint import fmpq


def add(out,k,terms):
    for n,c in terms:
        out[n] += k*c


def base(m,S):
    out=Counter()
    add(out,S,[(m,-2),(m+1,2),(m*m,-1),(m*(m+1),2),((m+1)**2,-1)])
    add(out,3*abs(S),[(m,6),(2*m,-3),(3*m,-2),(6*m,1)])
    return out


def R(i,a):
    return [(i,(i+1)*a),(a*i,-(i+1)),(i+1,-i*a),(a*(i+1),i)]


@lru_cache(None)
def h(n):
    H=fmpq.harmonic(n)
    return Q(int(H.numerator),int(H.denominator))-Q(1,2*n)


def check(poly,S):
    assert sum(n*c for n,c in poly.items())==S
    L=Counter()
    for n,c in poly.items():
        assert type(c)==int
        for p,k in factorint(n).items():
            L[p]+=n*c*k
    assert not any(L.values())
    return -sum(c*n*h(n) for n,c in poly.items())


def split(d,primes):
    if d==1:
        return []
    if len(primes)==1:
        assert d%primes[0]==0
        return [d]
    mid=len(primes)//2
    left=prod(primes[:mid])
    a=gcd(left,d)
    while (r:=gcd(a,d//a))>1:
        a*=r
    return split(a,primes[:mid])+split(d//a,primes[mid:])


def represent(y,limit=0):
    assert y>0
    e=(y.denominator & -y.denominator).bit_length()-1
    original=y
    terms=[]
    if e:
        mod=1<<e
        i0=((mod*2-1)*pow(3,-1,mod*4))%(mod*4)
        i=i0+4*mod*(int(1/(2*y))+1)
        value=Q(2*(2*i+1),(3*i+1)*(3*i+2))
        def red(t):
            return t.numerator*pow(t.denominator,-1,mod)%mod
        b=red(mod*y)*pow(red(mod*value),-1,mod)%mod
        terms.append((b,i,3))
        y-=b*value
    assert y>0 and y.denominator%2
    if limit:
        primes=list(primerange(2,limit+1))
        if terms:
            idx=terms[0][1]
            primes.extend(p for p in factorint((3*idx+1)*(3*idx+2)) if p>limit)
        factors=split(y.denominator,primes)
    else:
        factors=[int(p**a) for p,a in factorint(y.denominator).items()]
    B=2*int((1+len(factors))/y)+3
    rem=2*B*y.numerator
    for q in factors:
        a=(rem%q)*pow((y.denominator//q)%q,-1,q)%q
        rem-=a*(y.denominator//q)
        terms.append((a,(B*q-1)//2,2))
    assert rem%y.denominator==0 and rem>0
    terms.append((rem//y.denominator,(B-1)//2,2))
    assert all(b>=0 and i>0 for b,i,a in terms)
    exact=sum(b*(fmpq(1,2*(2*i+1)) if a==2 else fmpq(2*(2*i+1),(3*i+1)*(3*i+2))) for b,i,a in terms)
    assert exact==fmpq(original.numerator,original.denominator)
    return terms


if __name__=='__main__':
    for i in range(1,70):
        for a in (2,3):
            out=Counter()
            add(out,1,R(i,a))
            assert check(out,0)==(Q(1,2*(2*i+1)) if a==2 else Q(2*(2*i+1),(3*i+1)*(3*i+2)))
    for n in range(1,101):
        for d in range(1,101):
            represent(Q(n,d))
    for S,A,m in [(1,0,4),(-1,-1,6),(2,1,50),(7,4,500)]:
        v=base(m,S)
        r=-check(v,S)-A
        cert=represent(r,max(v))
        print('S,A,m',S,A,m,'extra blocks',len(cert),'degree',max((m+1)**2,6*m,max(a*(i+1) for b,i,a in cert))-1)
        if m<=6:
            for b,i,a in cert:
                add(v,b,R(i,a))
            assert check(v,S)==-A
