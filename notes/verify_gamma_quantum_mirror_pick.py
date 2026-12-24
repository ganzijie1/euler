from math import factorial, log
from flint import fmpq as Q, fmpq_series as S, fmpq_mat, ctx


def order(a,p):
    def v(b):
        assert b
        h = 0
        while b%p==0:
            b //= p
            h += 1
        return h
    return v(a.p)-v(a.q)


def check(N):
    ctx.cap = 2*N+4
    H = [Q(0)]
    for i in range(1,ctx.cap):
        H.append(H[-1]+Q(1,i))
    w = S([0,1])
    I = S([Q(1,factorial(i)**2) for i in range(ctx.cap)])
    Z = (w*(-2*S([H[i]/factorial(i)**2 for i in range(ctx.cap)])/I).exp()).reversion()
    for p in range(5,N+1):
        if any(p%d==0 for d in range(2,p)):
            continue
        n = p
        while n<=N:
            D = fmpq_mat([[Z[i+j+1] for j in range(n)] for i in range(n)]).det()
            assert D>0
            v = order(D,p)
            assert v==(n-1)*order(Z[n+1],p)
            ratio = D/Z[n+1]**(n-1)
            assert (ratio.p-(-1)**((n-1)*(n-2)//2)*ratio.q)%p==0
            print(p,n,v,round((log(int(D.p))-log(int(D.q)))/n**2,6))
            n *= p


if __name__ == "__main__":
    check(50)
