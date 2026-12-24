"""Verify the order 28 certificate using only integer and rational arithmetic."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
from itertools import accumulate
import json

w=json.loads(Path(__file__).with_name("gamma_integer_dilation_28.json").read_text())
r,L,M=28,40,160
assert len(w)==M-L+1 and all(type(t)==int for t in w)
y=list(accumulate(w))
assert min(y)>=0 and y[-1]>0
H=list(accumulate([F(1,i) for i in range(1,M)],initial=F(0)))
A=sum(t*H[n-1] for n,t in enumerate(w,L))
assert A.denominator==1
powers=[F(0)]*(M+r)
for n,t in enumerate(w,L):
    for i in range(1,r+1):
        c=F(t*(-1)**(i-1)*comb(r,i),i)
        for j in range(i):
            powers[n+j]+=c
# Directly refactor every integer base into prime powers.
primes={}
for k in range(2,len(powers)):
    b=k
    for p in range(2,k+1):
        while b%p==0:
            primes[p]=primes.get(p,F(0))+powers[k]
            b//=p
assert not any(primes.values())
lo=hi=F(0)
cut=500
for n in range(L,cut):
    top=F(y[min(n,M)-L],n*comb(n+r,r))
    lo+=top/(r+1)
    hi+=top/(1+F(r*n,n+r))
hi+=F(y[-1],r*comb(cut-1+r,r))
assert F(707,10**15)<lo<hi<F(855,10**15)
print(y[-1],A,float(lo),float(hi))

