from math import comb
from sympy import factorint,prevprime
from flint import fmpz_mat

# Use each prime column to clear its valuation coordinate.
# Then only the binomial rows on the remaining columns matter.
def verify(L):
    p=int(prevprime(L+2))
    def v(n):
        return [comb(n,j) for j in range(L+1)]
    rows=[]
    for n in range(1,p*p+1):
        f=factorint(n)
        if f=={n:1}:
            continue
        row=v(n)
        for q,e in f.items():
            row=[a-e*b for a,b in zip(row,v(int(q)))]
        rows.append(row)
        if len(rows)>=L+1 and (n%32==0 or n==p*p):
            rows=fmpz_mat(rows).hnf().tolist()[:L+1]
    return len(rows)==L+1 and abs(fmpz_mat(rows).det())==1
print('failed L:',[L for L in range(1,41) if not verify(L)])
