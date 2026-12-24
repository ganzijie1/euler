"""Exact coefficient test for (-log(1-z))^d/(2-z) using differential recurrence."""
from fractions import Fraction as Q
from math import lcm,log
from sympy import primerange


def check(n=1200,degree=6):
    prev=[Q(1)]+[Q(0)]*n
    for d in range(1,degree+1):
        cumul=Q(0)
        p=[Q(0)]
        a=[Q(0)]
        den=1
        for j in range(1,n+1):
            cumul+=prev[j-1]
            p.append(d*cumul/j)
            a.append((p[-1]+a[-1])/2)
            den=lcm(den,a[-1].denominator)
        for prime in primerange(d+2,n+1):
            for k in range(1,d+1):
                j=k*prime+d-k
                if j>n:
                    break
                x=a[j]*prime**k
                assert x.denominator%prime
                from math import comb
                assert (2*x-comb(d,k)).numerator%prime==0
                assert den%prime**k==0
        print(d,round(log(den)/n,5),round(sum(1/j for j in range(1,d+1)),5))
        prev=p


if __name__=='__main__':
    check()
