"""Exact valuations and denominator checks for rational generators."""
from math import gcd, factorial, prod, log, pi, lcm
from fractions import Fraction as Q


def val(n,p):
    assert n
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k


def weight(p,d):
    e=2 if p==2 else 1
    tau=2 if p==2 else p-1
    a=1+p**e
    roots=[a**(tau*j) for j in range(1,d+1)]
    h=p**e*prod(1-z for z in roots)
    assert val(h,p)==e+d*(e+val(tau,p))+val(factorial(d),p)
    y=Q(a**tau)
    total=sum((y-1)/(z-1) for z in roots)
    assert total==(1-y)*sum(Q(1,1-z) for z in roots)


def denominator(A,B,d):
    assert A>B and gcd(A,B)==1
    L=1
    v=Q(0)
    for j in range(1,d+1):
        den=(A**j-B**j)//(A-B)
        L=lcm(L,den)
        v+=Q(B**(j-1),den)
    assert L%v.denominator==0
    return round(log(v.denominator)/(d*d*log(A)),6)


if __name__=='__main__':
    for p in (2,3,5,7,11):
        for d in range(1,33):
            weight(p,d)
    print('160 valuations passed, predicted ratio',3/pi**2)
    for a,b in ((2,1),(25,9),(121,100),(1009,1008)):
        print(a,b,[denominator(a,b,d) for d in (32,64,128,256)])
