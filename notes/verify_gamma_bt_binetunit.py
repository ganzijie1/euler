from fractions import Fraction as F
from math import factorial,lcm
from sympy import primerange


def v(a,p):
    a=F(a)
    if not a:
        return float("inf")
    n,d=a.numerator,a.denominator
    t=0
    while n%p==0:
        n//=p
        t+=1
    while d%p==0:
        d//=p
        t-=1
    return t


def mul(r,a,b):
    return [a*x+b*y for x,y in zip(r+[0],[0]+r)]


def weights(g,D,shift):
    r=[F(0)]*shift+[F(1)]
    for j in range(1,D+1):
        x=g**(2*j)
        r=mul(r,F(-1,x-1),F(x,x-1))
    s=sum(i*x for i,x in enumerate(r))
    return mul(r,1+s,-s)


def cost(p,D):
    h,c=(1,3) if p==2 else ((p-1)//2,1)
    k=D//h
    return c*k+v(factorial(k),p)+max(0,c-v(sum(F(1,j) for j in range(1,k+1)),p))


if __name__=='__main__':
    for p in primerange(2,32):
        h,c=(1,3) if p==2 else ((p-1)//2,1)
        g=next(g for g in range(2,2*p*p)
               if v(g**(2*h)-1,p)==c and all(pow(g,2*j,p)!=1 for j in range(1,h)))
        for D in range(1,21):
            w=weights(g,D,3)
            assert sum(w)==1 and sum(i*a for i,a in enumerate(w))==0
            for j in range(1,D+1):
                assert sum(a/g**(2*i*j) for i,a in enumerate(w))==0
            assert v(lcm(*(a.denominator for a in w)),p)==cost(p,D)
        print(p,g,cost(p,D))
