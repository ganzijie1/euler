from fractions import Fraction as F
from math import prod
from mpmath import mp

mp.dps=110


def evaluate(w,x):
    return sum(c*x**i for i,c in enumerate(w))


def multiply(w,z):
    v=[F(0)]*(len(w)+len(z)-1)
    for i,c in enumerate(w):
        for j,d in enumerate(z):
            v[i+j]+=c*d
    return v


def real(x):
    return mp.mpf(x.numerator)/x.denominator


def check(m):
    J=[1]+[2*j for j in range(1,m+1)]
    A=[F(1)]
    for j in J:
        A=multiply(A,[F(-1,2**j-1),F(2**j,2**j-1)])
    lam=sum(i*c for i,c in enumerate(A))
    P=[F(0)]*(m+2)
    for i,c in enumerate(A):
        p=[c]
        for j in range(m+2):
            if i!=j:
                p=multiply(p,[4**j,1])
        P=[u+v for u,v in zip(P,p)]
    assert P[:-2]==[0]*m and P[-1]==1 and P[-2]<0
    c=-P[-2]
    assert evaluate(A,1)==1
    err=[]
    for k in range(10):
        t=sum(real(v)*mp.harmonic(2**(i+k)) for i,v in enumerate(A))
        e=t-mp.euler-(k+real(lam))*mp.log(2)
        assert e>0 and (not err or err[-1]>e)
        err.append(e)
    for k in range(1,10):
        for i in range(k):
            z=[F(0)]*(k+1)
            z[-1]=1
            z[i]+=lam+k
            z[i+1]-=lam+k
            w=multiply(A,z)
            assert evaluate(w,1)==1 and sum(j*u for j,u in enumerate(w))==0
            assert all(evaluate(w,F(1,2**j))==0 for j in J)
            T=sum(real(u)*mp.harmonic(2**j) for j,u in enumerate(w))
            assert abs(T-mp.euler-err[k]-real(lam+k)*(err[i]-err[i+1]))<mp.mpf('1e-100')
    print(m,c,mp.nstr(err[-1],10))


if __name__=='__main__':
    for m in range(9):
        check(m)
