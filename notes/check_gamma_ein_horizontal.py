from flint import fmpz_mat
from math import factorial
from sympy import primerange

def index(rows):
    h=fmpz_mat(rows).hnf()
    v=1
    for j in range(h.ncols()):
        v*=int(h[j,j])
    return v

def check(n,J):
    f=factorial(n)
    rows=[]
    for j in J:
        t=[j**k*(f//factorial(k)) for k in range(n+1)]
        for k in range(n+1):
            rows.append(t[k::-1]+[0]*(n-k))
    a=index(rows)
    b=index(rows+[[1]+[0]*n])
    c=f
    for p in primerange(2,n+1):
        m=n//len({j%p for j in J})
        while m>=p:
            m//=p
            c//=p**m
    assert a*c==b*f,(J,n,c,b*f//a)
    return c

for J in ([0],[0,1],[0,6],[0,1,2],[0,1,2,3],[0,6,10,15],[-5,0,1,7,10]):
    print(J,[check(n,J) for n in range(1,19)][-1])
