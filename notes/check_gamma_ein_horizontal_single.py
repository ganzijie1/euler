from check_gamma_ein_horizontal_jet import index
from flint import fmpq, fmpq_mat
from math import factorial,lcm
from sympy import primerange

def coeffs(n,c):
    h=-c
    yield h
    for k in range(1,n+1):
        h+=fmpq(1,k)
        yield h/factorial(k)

def exact(n,c):
    t=list(coeffs(n,c))
    b=lcm(*(int(d.q) for d in t))
    rows=[[0]*i+[b]+[0]*(n-i) for i in range(n+1)]
    t=[int(d*b) for d in t]
    for i in range(n+1):
        rows.append(t[i::-1]+[0]*(n-i))
    return b*index(rows+[[1]+[0]*n])//index(rows)

def valuation(d,p):
    v=0
    while d%p==0:
        d//=p
        v+=1
    return v

def unit(n,start,p):
    d=list(coeffs(start+n,fmpq(0)))
    m=fmpq_mat([[d[start+i-j] for j in range(n)] for i in range(n)])
    return m.det().p%p!=0

for c in (fmpq(0),fmpq(1,2),fmpq(3,5),fmpq(-3,2)):
    count=0
    skipped=[]
    for n in range(2,46):
        C=exact(n,c)
        for p in primerange(3,n+1):
            if n>=p*p or c.q%p==0:
                continue
            a=n//p
            m=a//2
            if not all(unit(k+1,k,p) for k in range(1,m+1)) or (a%2==0 and not unit(m,m,p)):
                skipped.append((n,p))
                continue
            assert valuation(C,p)==m+1+(a==1),(c,n,p,C)
            count+=1
    print(c,count,skipped)
