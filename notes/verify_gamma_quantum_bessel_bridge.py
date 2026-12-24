from flint import fmpq as Q, fmpq_series as S, ctx
from math import factorial


def series(n):
    a = [Q(1),Q(n)]
    for j in range(2,ctx.cap):
        a.append((n*a[-1]+a[-2])/(j*j))
    A = S(a)
    t = S([0,1])
    G = ((1-1/(A*A))/t).integral()
    v = (2*t+n*t*t)/(1+n*n)
    return A(v), G(v)*Q(2+n*n,1+n*n)


def logtwo(p,prec):
    y = pow(2,p-1,p**prec)-1
    return sum(Q((-1)**(j+1)*y**j,j*(p-1)) for j in range(1,2*prec+2))


def verify():
    ctx.cap = 32
    I, G = series(0)
    H = Q(0)
    for j in range(15):
        if j:
            H += Q(1,j)
        assert I[2*j] == Q(1,factorial(j)**2)
        assert (I*G)[2*j] == 2*H*I[2*j]
    count = 0
    for p,levels in [(5,5),(7,4),(11,3),(13,3),(17,3),(31,2),(37,2)]:
        for k in range(1,levels+1):
            n = p**k
            shell = sum(Q(1,j) for j in range(1,(n+1)//2) if j%p)
            delta = shell+Q(2*(p-1),p)*logtwo(p,2*k+2)
            assert delta.q%p and delta.p%(n*n)==0
            A,V = series(n)
            for j in range(min(p,30)):
                for diff in [A[j]-I[j],V[j]-G[j]]:
                    assert diff.q%p and diff.p%n==0
                    count += 1
    print("22 shells and",count,"coefficient comparisons")


if __name__ == "__main__":
    verify()
