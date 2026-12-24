"""Compute the exact harmonic projection of short mixed differences."""
from math import gcd, lcm, comb, factorial, prod
from fractions import Fraction as Q


def projection(d, M, L):
    N = L*(L+1)
    D = lcm(*range(1,N+1))
    H = [0]
    s = 0
    for i in range(1,N+1):
        s += D//i
        H.append(2*s-D//i)
    common = 0
    for end,other in ((L,L+1),(L+1,L)):
        for j in range(M+1,other+1):
            r = [i**d * (H[i*j]-H[i*(j-1)]) for i in range(M,end+1)]
            for _ in range(d+1):
                r = [b-a for a,b in zip(r,r[1:])]
            common = gcd(common,*r)
    assert common==2, (d,M,L,common)
    print('projection',d,M,L,N,D.bit_length(),flush=True)


def pole(d,j,l,a):
    k = 2*d+j
    v = [Q(0)]
    for i in range(1,j*(a+k+1)+1):
        v.append(v[-1]+Q(1,i))
    def h(i):
        return v[i]-Q(1,2*i)
    def P(x):
        return (x*(x+1))**d*prod(j*x+r for r in range(1,j) if r!=l)
    def r(i):
        return h(i*j)-h(i*j//2)
    direct = sum((-1)**(k-t)*comb(k,t)*P(a+t)*(r(a+t+1)-r(a+t))
                 for t in range(k+1))
    formula = P(-Q(l,j))*(-1)**k*factorial(k)*j**k/prod(j*i+l for i in range(a,a+k+1))
    assert direct==formula!=0


if __name__=='__main__':
    for d in (2,4,6,8,10,12):
        projection(d,2*d,8*d)
    for d in (2,4,6):
        for j in (2,4,6,8,12):
            for l in range(1,j,2):
                pole(d,j,l,2*d)
    print('48 exact pole identities passed')
