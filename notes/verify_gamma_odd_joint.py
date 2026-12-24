"""Compute the projected lattice of (mass, D times the harmonic output)."""
from flint import fmpz_mat
from math import comb, lcm
from sympy import factorint, primerange

def check(m,N):
    den=lcm(*range(1,2*N,2))
    g=0
    C=[None]
    for i in range(1,N+1):
        g+=2*(den//(2*i-1))
        C.append([comb(i,j) for j in range(1,m)]+[1,g])
    rows=[[3*a-2*b for a,b in zip(C[1],C[2])]]
    for i in range(2,N+1):
        factors=factorint(i)
        if i in factors:
            continue
        rows.append([C[i][j]-C[1][j]-sum(int(e)*(C[int(r)][j]-C[1][j]) for r,e in factors.items()) for j in range(m+1)])
    H=fmpz_mat(rows).hnf()
    T=1
    for p in primerange(3,m+1):
        q=p
        while q*p<=N:
            q*=p
        if q<=m:
            T*=p**(1+(m-q)//(q-q//p))
    step=2**(2*m-1-(m-1).bit_count())
    d2=lcm(*range(1,2*N-2,2)) if N in factorint(N) else den
    step*=den//d2
    assert all(H[i,i] for i in range(m-1))
    actual=(int(H[m-1,m-1]),int(H[m-1,m]),int(H[m,m]))
    assert actual==(T,0,step),(m,N,actual,T,step)
    return T,step

if __name__=='__main__':
    for m,N in [(8,31),(10,37),(12,64),(16,105),(20,151),(25,211),(26,120),(45,123),(50,124),(49,260),(28,283),(32,400),(36,450),(41,563),(48,768)]:
        print(m,N,check(m,N),flush=True)
