from flint import fmpq, fmpq_poly, ctx, fmpq_series
from gamma_gregorylarge_data import data
from math import comb

def verify(H):
    N=H.degree()+2
    ctx.cap=3*N+4
    A=fmpq_series([fmpq(1,i+1) for i in range(ctx.cap)])
    B=1/A
    q=fmpq_series([H[N-2-j] for j in range(N-1)])*B
    U=fmpq_poly([q[N-1-j] for j in range(N)])
    def integ(F,j):
        return sum(F[i]/(i+j+1) for i in range(F.degree()+1))
    def w(F,j):
        return -sum(F[i]*B[i+j+2] for i in range(F.degree()+1))
    assert integ(U,0)==0
    assert integ(U*U,0)==w(H*H,0)
    for j in range(N-1):
        assert H[j]==sum(U[i]/(i-j) for i in range(j+1,N))
        assert w(H,j)==-q[N+j]
        assert integ(U,j+1)==sum(w(H,k)/(j-k+1) for k in range(j+1))
    return N
if __name__=='__main__':
    print([verify(fmpq_poly([(-1)**j*sum(x*comb(i,j) for i,x in enumerate(c)) for j in range(len(c)-2,-1,-1)])) for c in data],flush=True)
    print(sum(verify(fmpq_poly([0]*j+[1])) for j in range(32)))
