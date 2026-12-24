"""Exact minimum height of two independent outputs for two rational columns."""
from math import log
from verify_gamma_dickmanrecipbinet import interpolant, value


def certificate(a,b):
    assert a < b
    def cols(x):
        i,j=x
        return b*i-j,j-a*i
    def dot(x,y):
        return sum(i*j for i,j in zip(cols(x),cols(y)))
    def add(y,t,x):
        return y[0]+t*x[0], y[1]+t*x[1]
    def height(x):
        return max(map(abs,cols(x)))/(b-a)
    x,y=(1,0),(0,1)
    while True:
        if dot(y,y)<dot(x,x):
            x,y=y,x
        q=round(dot(x,y)/dot(x,x))
        if not q:
            break
        y=add(y,-q,x)
    assert abs(x[0]*y[1]-x[1]*y[0])==1
    assert abs(2*dot(x,y))<=dot(x,x)<=dot(y,y)
    s,t=cols(x)
    u,v=cols(y)
    slopes=[s,-s,t,-t]
    offsets=[u,-u,v,-v]
    tests={0}
    for i in range(4):
        for j in range(i):
            if slopes[i]!=slopes[j]:
                h=(offsets[j]-offsets[i])//(slopes[i]-slopes[j])
                tests.update(range(h-1,h+3))
    choices=[x]+[add(y,k,x) for k in tests]
    choices.sort(key=height)
    return height(choices[1]),choices[:2]


if __name__=="__main__":
    from fractions import Fraction
    def normalized(n):
        a,b=[value(interpolant(i),0) for i in (n,2*n)]
        D,pair=certificate(a,b)
        z=D*(b-a)
        assert 2*D*z>=1
        bound=1/(z+2*D*Fraction(8,9**(2*n)))
        return z,bound
    for n in [4,8,16,32,64]:
        z,bound=normalized(n)
        print(n,"denominator at least", -(-bound.numerator//bound.denominator))
    z={n: normalized(n)[0] for n in range(2,42)}
    print("increases", [n for n in range(2,41) if z[n+1]>z[n]])
    print("large drops",sum(5*z[n+1]<2*z[n] for n in range(2,41)))
