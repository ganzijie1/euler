from math import factorial, comb, lcm, gcd, prod
from fractions import Fraction as F
from sympy import primerange, isprime, factorint
from verify_gamma_betacost import v3, mul


def diff(b,D,x,g):
    value = F(0)
    total = F(0)
    for i in range(D+2):
        y = x+i*b
        if i:
            value += sum(F(b,g*y-j*b) for j in range(g))-F(b,y)
        total += value*(-1)**i*comb(D+1,i)*y**D
    return total


def three(k,m):
    b = 3**k
    d = 2*b//3
    deg = 2*m+2
    coeff = mul([-1]+[0]*(d-1)+[1], [-1,1])
    for i in [1]+list(range(2,2*m+1,2)):
        coeff=mul(coeff,[-1,2**i])
    result = F(0)
    for i in range(len(coeff)-1):
        tail=sum(coeff[i+1:])
        u=2**i
        y=u%b
        t=(u-y)//b
        for h in range(deg+1):
            a=y+b*h
            c=tail*F(a,u)**deg*prod(F(t-l,h-l) for l in range(deg+1) if l!=h)
            result += c*(sum(F(b,j) for j in range(2*a,0,-b))-sum(F(b,j) for j in range(a,0,-b)))
    r=2*k*(m+1)+k+m+v3(factorial(m+1))
    assert v3(result.numerator)-v3(result.denominator)==r
    return result*result.denominator,r


def check(k,m,N):
    b=3**k
    D=2*m
    assert N>=100*b*b*(D+1)**2
    y,r=three(k,m)
    step=int(y)
    goal=1
    count=0
    for p in primerange(2,N-b+1):
        if p==3:
            continue
        q=p
        while q*p<=N-b:
            q*=p
        if p==2 and q+2*b>N and isprime(q+b):
            q//=2
        if p>2:
            g,u=2,(q+b)//2
        elif q+2*b<=N:
            g,u=2,q//2+b
        else:
            g=min(factorint(q+b))
            u=(q+b)//g
        x=u-(D+1)*b
        assert x>0 and x%3 and g*u<=N
        v=diff(b,D,x,g)
        assert v.denominator%q==0
        step=gcd(step,v.numerator)
        goal=lcm(goal,v.denominator)
        count+=1
    for x in range(1,6*(D+1)+1):
        if x%3:
            step=gcd(step,diff(b,D,x,2).numerator)
    assert step==3**r
    expected=lcm(*(i for i in range(1,N-b+1) if i%3)) if N<12000 else None
    if expected:
        q=expected&-expected
        if q+2*b>N and isprime(q+b):
            expected//=2
        assert goal==expected
    print(k,m,N,count,'checked',flush=True)


if __name__=='__main__':
    for k in range(1,5):
        for m in range(1,7):
            three(k,m)
    for N in (8100,8195,8199,16387):
        check(1,1,N)
