"""Exact integer tests of the two alternating bounds at prime scales."""
from flint import fmpq as Q
from sympy import primerange
from math import lcm


def test(limit):
    coeff=[Q.bernoulli(2*j)/(2*j) for j in range(1,limit//3+1)]
    L=4
    prev=1
    hits=[]
    totals=[0,0]
    for p in primerange(31,limit):
        for v in range(prev+1,p+1):
            L=4*lcm(L//4,v)
        prev=p
        b=p.bit_length()-1
        s=p//3
        a=0
        for j in range(1,s+1):
            c=L*coeff[j-1]
            assert c.q==1
            before=a<<(2*b)
            a=before+int(c)*(1+b*((1<<(2*j))-1))
        unit=1<<(2*b*s)
        assert (before-a)*(-1)**s>0
        assert abs(before-a)<unit
        lo,hi=sorted((before,a))
        if lo//unit!=hi//unit or lo%unit==0:
            hits.append(p)
        totals[int((a%unit)*2>unit)]+=1
    print(limit,hits,totals)


if __name__=='__main__':
    test(3000)
