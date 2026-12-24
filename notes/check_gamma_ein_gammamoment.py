from flint import fmpq
from sympy import factorint
from math import log
import mpmath as mp

def approx(n):
    t=fmpq(1)
    s=fmpq(-1,n)
    for k in range(1,n+1):
        t*=fmpq(-(n-k+1)*(n+k-1),k*n)
        s+=(2+t)/k
    return s

def valuation(x,p):
    h=0
    while x%p==0:
        h+=1
        x//=p
    return h

def fact(n,p):
    v=0
    while n:
        n//=p
        v+=n
    return v

count=0
for n in list(range(2,321))+[511,512,1024,2048]:
    a=approx(n)
    for p,h in factorint(n).items():
        if p**h*h*log(p)>4*log(2*n):
            assert valuation(int(a.q),p)==(n+1)*h-fact(2*n-1,p)+fact(n-1,p)
            count+=1
    if n>=64 and (n&(n-1)==0 or n==511):
        with mp.workdps(n//10+45):
            r=(3+mp.sqrt(5))/2
            f=1-r+mp.log(r*(r-1))
            main=(-1)**n*(r-1)*mp.exp(n*f)/(n*r*r*mp.sqrt(r**-2+(r-1)**-2))
            err=mp.mpf(int(a.p))/int(a.q)-mp.euler-mp.log(n)
            print(n,mp.nstr(err/main,10))
print(count)
