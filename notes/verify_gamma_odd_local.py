from math import comb
from flint import fmpz_mat
from sympy import primerange, factorint

def local(m,N):
    primes=list(primerange(2,N+1))
    prev={}
    rows=[]
    for i in range(1,N+1):
        curr=factorint(i)
        row=[comb(i-1,j) for j in range(m-1)]+[curr.get(p,0)-prev.get(p,0)+2*(i==1 and p==2) for p in primes]+[int(i==1)]
        rows.append([(2*i-1)*x for x in row]+[2])
        prev=curr
    H=fmpz_mat(rows).hnf()
    n=len(rows[0])
    result=[int(H[n-2,n-2]),int(H[n-2,n-1]),int(H[n-1,n-1])//2**(2*m-1-(m-1).bit_count())]
    return result
if __name__=='__main__':
    for m in range(5,19):
        print(m,local(m,m*m),flush=True)
