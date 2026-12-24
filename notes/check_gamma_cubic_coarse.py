"""Check dyadic reduction of the weighted triangular kernels exactly."""
from collections import defaultdict
from fractions import Fraction as F
from math import lcm
from sympy import primerange
from check_gamma_cubic_interpolate import plus,recipe,e,d,value,split


def tent(out,n,a,z):
    h = 1
    while True:
        lo,hi = a*(n-1)//h,a*(n+1)//h+1
        def t(x):
            return round(F(z*max(0,a-abs(h*x-a*n)),h*h))
        if 2*h>a:
            for x in range(lo,hi+1):
                if t(x):
                    plus(out,t(x),recipe(x))
            break
        def coarser(x):
            return round(F(z*max(0,a-abs(2*h*x-a*n)),4*h*h))
        for x in range(lo-2,hi+3):
            if x%2:
                j=x//2
                v=t(x)-2*(coarser(j)+coarser(j+1))
                if v:
                    out[j]+=2*v
            else:
                v=t(x)-4*coarser(x//2)
                assert abs(v)<=3
                if v:
                    plus(out,v,recipe(x))
        h*=2


def decompose(R,r):
    J=6*R.bit_length()
    powers=[1]
    for p in primerange(2,J+1):
        a=p
        while a*p<=J:
            a*=p
        powers.append(a)
    L=lcm(*powers)
    out=defaultdict(int,{R:round(d(R)*r)})
    for n,c in split(((i,e(i)) for i in range(R,10*R+1)),L*(r-value(dict([(R,out[R])])))):
        for a,z in split(((i,i) for i in powers),F(c,L)):
            tent(out,n,a,z)
    return {i:c for i,c in out.items() if c}


if __name__=='__main__':
    count=0
    for n in (23,24,29,30,120,210):
        for a in range(1,65):
            for z in (1,-(a//2),a//3):
                out=defaultdict(int)
                tent(out,n,a,z)
                assert value(out)==F(z,a*e(n))
                count+=1
    print(count,'tents checked',flush=True)
    for R in (12,25,50,100):
        L=2*lcm(*range(1,2*R+1))
        for r in (F(1,L),F(-L//(R**3),L),F(L//(R**2)+17,L)):
            v=decompose(R,r)
            assert value(v)==r and min(v)>=R//2
            print(R,len(v),max(v),sum(map(abs,v.values())),flush=True)
