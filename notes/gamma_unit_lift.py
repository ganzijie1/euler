"""Exact dyadic lifting in the ordered unit fractions. Standard library only."""
from fractions import Fraction as Q
from math import gcd, lcm, isqrt


def F(n):
    return sum((Q(1,i) for i in range(1,n)),Q(1,2*n))+Q(1,12*n*n)


def d(n):
    return 16*n*n*(n+1)**2*(2*n+1)


def lift(x, target):
    prefix=[d(x)]
    for n in range(x+1,2*x):
        prefix.append(lcm(prefix[-1],d(n)))
    v=target*prefix[-1]
    assert v.denominator==1
    z=int(v)
    coeff=[0]*x
    loss=Q(0)
    for i in range(x-1,0,-1):
        b=d(x+i)
        g=gcd(prefix[i-1],b)
        loss+=Q(1,g)
        m=b//g
        u=prefix[i]//b
        c=(z*pow(u,-1,m)+m//2)%m-m//2
        assert (z-u*c)%m==0
        z=(z-u*c)//m
        coeff[i]=c
    coeff[0]=z
    terms=[Q(c,d(x+i)) for i,c in enumerate(coeff)]
    cost=sum(map(abs,terms))
    assert sum(terms)==target and cost<=abs(target)+loss
    return coeff,cost,loss


def check(k):
    x=2**k
    p=next(a for a in range(2*x+1,4*x,2)
           if all(a%i for i in range(3,isqrt(a)+1,2)))
    seed=(k+1)*F(x)-k*F(2*x)
    def candidate(t):
        a=round(p*t*seed)
        if a%p:
            return abs(p*t*seed-a),t,a
        return Q(1),t,a
    gap,t,a=min(candidate(t) for t in range(1,x*x+1))
    assert a%p
    coeff,cost,loss=lift(x,Q(a,p)-t*seed)
    w=[0]*(4*x+1)
    w[x]=(k+1)*t
    w[2*x]=-k*t
    for n,c in enumerate(coeff,x):
        w[2*n+2]+=c
        w[n+1]-=c
        w[2*n]-=c
        w[n]+=c
    total=Q(0)
    h=Q(0)
    for n in range(1,4*x+1):
        total+=w[n]*(h+Q(1,2*n)+Q(1,12*n*n))
        h+=Q(1,n)
    assert total==Q(a,p) and sum(w)==t
    err=p*(cost+Q(t*(16*(k+1)+k),1920*x**4))
    print(x,p,t,a,float(gap),float(p*loss),float(err),flush=True)


if __name__=='__main__':
    for n in range(2,64):
        assert F(2*n+2)-F(n+1)-F(2*n)+F(n)==Q(1,d(n))
    for k in range(3,9):
        check(k)
