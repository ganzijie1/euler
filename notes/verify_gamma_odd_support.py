"""Exact row lattice after eliminating prime columns and the mass."""
from flint import fmpz_mat
from math import comb, gcd, lcm
from sympy import factorint,prevprime
def check(m):
    p=int(prevprime(m+1))
    N=p*p
    den=lcm(*range(1,2*N,2))
    v=[0]*(N+1)
    for i in range(1,N+1):
        v[i]=v[i-1]+2*(den//(2*i-1))
    def col(i):
        return [comb(i,j) for j in range(1,m)]+[v[i]]
    C=[col(i) for i in range(N+1)]
    rows=[]
    for i in range(2,N+1):
        factors=factorint(i)
        if i in factors: continue
        rows.append([C[i][j]-C[1][j]-sum(int(e)*(C[int(r)][j]-C[1][j]) for r,e in factors.items()) for j in range(m)])
    H=fmpz_mat(rows).hnf()
    assert all(H[j,j]==1 for j in range(m-1))
    step=int(H[m-1,m-1])
    target=[3*a-2*b for a,b in zip(C[1],C[2])]
    for j in range(m-1):
        t=target[j]
        target=[v-t*int(H[j,l]) for l,v in enumerate(target)]
    assert not any(target[:-1])
    b=2*m-1-(m-1).bit_count()
    assert step==2**b and target[-1]%(2**b)==0
    print(m,N,step//2**b,den.bit_length(),flush=True)
if __name__=='__main__':
    for m in range(5,29):
        check(m)

