from fractions import Fraction as F
from math import comb, factorial, prod
from sympy import bernoulli
from functools import cache


@cache
def lead(d, a):
    xs = range(a,a+d+1)
    return F(2*factorial(d)**2,d+2)*abs(F(bernoulli(d+2)))*sum(F(1,x) for x in xs)/prod(xs)


def shift(d,j):
    lo,hi=0,1
    while (1<<j)*lead(d,hi)>F(3,4):
        lo,hi=hi,hi*2
    while hi-lo>1:
        mid=(hi+lo)//2
        if (1<<j)*lead(d,mid)>F(3,4):
            lo=mid
        else:
            hi=mid
    return hi


@cache
def value(d,a):
    xs=range(a,a+d+1)
    cs=[(-1)**i*comb(d,i)*x**d for i,x in enumerate(xs)]
    points=set(xs)|{x*y for x in xs for y in xs}
    hh={}
    acc=F()
    for i in range(1,max(points)+1):
        acc+=F(1,i)
        if i in points:
            hh[i]=acc-F(1,2*i)
    return sum(c*k*(hh[x]+hh[y]-hh[x*y]) for c,x in zip(cs,xs) for k,y in zip(cs,xs))


def run(d):
    q=((d+1)*(d+2))**2
    res=[]
    for j in range((2*q-1).bit_length()+1):
        a=shift(d,j)
        y=(1<<j)*value(d,a)+F(1,2)
        res.append(y.numerator//y.denominator%2)
    print(d,len(res),res.count(0),''.join(map(str,res)),flush=True)


if __name__=='__main__':
    for d in range(4,15,2):
        run(d)
