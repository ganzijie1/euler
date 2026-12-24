from flint import fmpq as Q, fmpq_series as S, ctx, fmpq_mat
from math import factorial,comb


def coeffs(N):
    ctx.cap = N+3
    w = S([0,1])
    H = [Q(0)]
    for i in range(1,ctx.cap):
        H.append(H[-1]+Q(1,i))
    I = S([Q(1,factorial(i)**2) for i in range(ctx.cap)])
    W = w*(-2*S([H[i]/factorial(i)**2 for i in range(ctx.cap)])/I).exp()
    return W.reversion()


def verify(q,N,Z):
    w = S([0,1])
    U = w*(-q*w).exp()/(q-(q-1)*w)
    B = Z(U)
    b = [B[i+1] for i in range(N+1)]
    for n in range(12):
        assert b[n]==sum(Z[l]/q**l*sum(comb(n-s,l-1)*((q-1)/q)**(n+1-l-s)
                                       *(-q*l)**s/factorial(s) for s in range(n+2-l))
                         for l in range(1,n+2))
    bad = []
    for j in range(N+1):
        for i,t in enumerate(b):
            if t<=0:
                bad.append((i+j,i,j))
        b = [x-y for x,y in zip(b,b[1:])]
    signs = []
    for n in range(1,13):
        det = fmpq_mat([[B[i+j+1] for j in range(n)] for i in range(n)]).det()
        signs.append("+" if det>0 else "-" if det<0 else "0")
    print(q,min(bad,default=None),"".join(signs),flush=True)


if __name__=="__main__":
    N = 100
    Z = coeffs(N)
    for a in [110000,115000,115400,115430,115443,115444,115450,115500,116000]:
        verify(Q(a,100000),N,Z)
