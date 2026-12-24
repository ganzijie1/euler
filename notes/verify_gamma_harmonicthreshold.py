from math import gcd,lcm,isqrt
from sympy import nextprime
from fractions import Fraction as F


def threshold(M):
    p=int(nextprime(isqrt(M)))
    s=p-2
    for l in range(1,s+1):
        g=2**l-1
        for b in range(3,M//(l+1)+1):
            if g==1:
                break
            g=gcd(g,pow(b,l,g)-1)
        assert g==1,(M,l,g)
    L=lcm(*range(1,M+1))
    seq=[L//((2*j+1)*(2*j+2)) for j in range(1,M//2)]
    for i in range(s):
        seq=[x-y for x,y in zip(seq,seq[1:])]
    return gcd(*seq)


if __name__=='__main__':
    failures=[]
    for M in range(16,1001,2):
        u=threshold(M)
        if u!=1:
            failures.append((M,u))
    print('small exceptions',failures)
    for p in [37,53,79,107]:
        for M in [p*p-1,p*p+1]:
            assert threshold(M)==1
        print('near',p*p,'passed')
