from math import comb, lcm, factorial, prod
from flint import arb, ctx, fmpq as Q


def den(j):
    return 2*j*(2*j+1)*comb(2*j,j)


def weights(r):
    C=2*lcm(*range(1,2*r+2))
    assert C==lcm(*(den(j) for j in range(1,r+1)))
    w=[0]*(2*r+1)
    w[r]=C
    for j in range(1,r+1):
        for k in range(-j,j+1):
            w[k+r]-=(-1)**abs(k)*(C//den(j))*comb(2*j,j+k)
    assert sum(w)==C and w==w[::-1]
    return C,w


def check(limit=160):
    ctx.prec=8*limit
    grid=[arb(i).log() for i in range(1,2*limit+1)]
    for N in range(2,limit+1):
        r=N//2
        C,w=weights(r)
        h=sum(Q(1,i) for i in range(1,N+1))-Q(1,2*N)
        assert (C*h).denominator==1
        y=sum(a*grid[N-r+i-1] for i,a in enumerate(w))
        err=(-1)**r*(C*(arb.const_euler()-arb(h))+y)
        upper=Q(C*factorial(2*r+2),2*den(r+1)*(r+1)*prod(N*N-i*i for i in range(r+1)))
        assert 0<err<arb(upper)
        if N in (10,40,80,160):
            print(N, float(err), float(arb(upper)))


if __name__=='__main__':
    check()
