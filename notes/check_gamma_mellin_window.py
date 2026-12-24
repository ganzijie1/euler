"""Exact finite window comparison by exponential generating series."""
from flint import fmpz
from math import factorial,log
from fractions import Fraction


def check(nlist, bound):
    limit = max(nlist)*26//25
    # Coefficients of (1-z)^(-1) V(-log(1-z)) from the rising factorial.
    indices={i for n in nlist for i in range(n,26*n//25+1)}
    values = [[],[],[]]
    f = [fmpz(1)]
    v = [[fmpz(0)] for _ in values]
    row=[fmpz(1)]
    for n in range(1,limit+1):
        f.append(n*f[-1])
        k=n//2
        w=(-1)**k*(f[2*k]//f[k])
        v[0].append(-3*w if n%2==0 else fmpz(0))
        v[1].append(w if n%2 else fmpz(0))
        r=-6*w if n%2==0 else fmpz(0)
        if n%3==0:
            r+=6*(-1)**(n//3)*(f[n]//f[n//3])
        v[2].append((1+n)*r//n)
        row = [n*row[0]]+[row[i-1]+n*row[i] for i in range(1,n)]+[fmpz(1)]
        if n not in indices:
            continue
        for arr,seq in zip(values,v):
            arr.append((n,sum(i*j for i,j in zip(row,seq))))
    for n in nlist:
        end=26*n//25
        for idx,arr in enumerate(values):
            den = f[end]*(7 if idx==0 else 1)
            data = [num*(f[end]//f[j]) for j,num in arr if n<=j<=end]
            span=max(data)-min(data)
            def cost(m):
                r=fmpz(0)
                for x in data:
                    residue=(m*x)%den
                    r=max(r,min(residue,den-residue))
                return r
            best,m=min((cost(m),m) for m in range(1,bound+1))
            print(n,idx,m,float(Fraction(int(best),int(span))),flush=True)


if __name__=="__main__":
    check([596,2000],60)
