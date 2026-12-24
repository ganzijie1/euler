from math import lcm, isqrt
from fractions import Fraction
from flint import fmpz_mat
from sympy import primerange


def certificate(start,end):
    primes=list(primerange(2,end+2))
    d=lcm(*range(1,end+2))
    h=[0]
    for i in range(1,end+2):
        h.append(h[-1]+d//i)
    rows=[]
    for i in range(start,end+1):
        m=i*(i+1)
        row=[]
        for p in primes:
            count=0
            while m%p==0:
                m//=p
                count+=1
            row.append(count)
        assert m==1
        rows.append(row+[(h[i-1]+4*h[i]+h[i+1])%d])
    rows.append([0]*len(primes)+[d])
    rows.append([-1]+[0]*len(primes))
    size=len(rows)
    scale=end**6
    mat=fmpz_mat([[int(i==j)*(end**3 if j==size-1 else 1)
                   for j in range(size)]+[x*scale for x in row] for i,row in enumerate(rows)])
    for r in mat.lll().tolist():
        if abs(r[size-1])!=end**3 or any(r[size:]):
            continue
        b=[int(x)*(1 if r[size-1]>0 else -1) for x in r[:size-2]]
        if any(abs(x)>isqrt(i**5) for i,x in enumerate(b,start)):
            continue
        prod=Fraction(1)
        total=0
        for i,x in enumerate(b,start):
            prod*=Fraction(i*(i+1))**x
            total+=x*(h[i-1]+4*h[i]+h[i+1])
        assert prod==2 and total%d==0
        err=sum(Fraction(abs(x),i**2*(i+1)**2) for i,x in enumerate(b,start))
        print(start,end,sum(b),total//d,max(map(abs,b)),float(err),flush=True)
        return b


if __name__=="__main__":
    for start in (5,10,20,30,50):
        for length in (30,50,80,120):
            b=certificate(start,start+length-1)
            if b:
                if start==5:
                    print(b)
                break
        assert b
