"""Exact piecewise finite differences and certified rational output construction."""
from math import comb,factorial
from fractions import Fraction as F
import mpmath as mp

def group(first,step,m,j):
    if not m: return 0
    if m<=j:
        return sum(comb(first+step*i+j-1,j-1) for i in range(m))
    row=[comb(first+step*i+j-1,j-1) for i in range(j)]
    v=0
    for t in range(j):
        v+=row[0]*comb(m,t+1)
        row=[x-y for x,y in zip(row[1:],row)]
    return v

def moments(k,d,B=128):
    n=1<<k
    assert n%B==0
    S=[comb(n+j-1,j)**2 for j in range(1,d+1)]
    for s in range(B,2*B):
        a,b=s*n//B,(s+1)*n//B
        x=n*B//s
        for r in range(k+1):
            step=1<<r
            first=((a+step-1)//step)*step
            if first>=b: continue
            count=(b-1-first)//step+1
            for j in range(1,d+1):
                val=group(first,step,count,j)
                S[j-1]+=(k if r==0 else -step)*val*comb(x+j-1,j)
    if k<=14:
        for j in range(1,d+1):
            compare=comb(n+j-1,j)**2
            for a in range(n,2*n):
                x=n*B//(a*B//n)
                compare+=(k+2-2*(a&-a))*comb(a+j-1,j-1)*comb(x+j-1,j)
            assert S[j-1]==compare
    return [F(factorial(j)*s*comb(n+j-1,j)**(k-1),comb(2*n-1,j)**k) for j,s in enumerate(S,1)]
def check(k):
    d=k-1+k%2
    T=moments(k,d)
    A=sum((1+(-1)**j*comb(d,j)*T[j-1])/j for j in range(1,d+1))
    with mp.workprec(20*k+128):
        err=mp.mpf(A.numerator)/A.denominator-mp.euler
        print(k,d,A.denominator.bit_length(),mp.nstr(-mp.log(abs(err),2),9),flush=True)
if __name__=='__main__':
    for k in [8,12,14,20,28,36]:
        check(k)

