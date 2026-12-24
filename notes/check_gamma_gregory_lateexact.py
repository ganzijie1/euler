from math import prod
from random import Random
from sympy import primerange


def falling(x,n):
    return prod(range(x-n+1,x+1))


def run():
    rng=Random(1729)
    count=0
    for N in range(24,120):
        D=rng.randrange(4, min(18,N//2))
        g=[rng.randrange(-9,10) for _ in range(D+1)]
        from math import comb
        a=[(-1)**i*sum(g[j]*comb(j,i) for j in range(i,D+1)) for i in range(D+1)]
        for y in range(1,N+1):
            R=sum(g[j]*(-1)**j*falling(y-1,j)*falling(N-y,D-j) for j in range(D+1))
            assert R==sum(a[i]*falling(N-1-D+i,i)*falling(N-y,D-i) for i in range(D+1))
            r=N-1-D
            c=sum(g[j]*(-1)**(y-1-j)*comb(r,y-1-j) for j in range(min(y,D+1)))
            assert falling(N-1,D)*c==(-1)**(y-1)*comb(N-1,y-1)*R
        for p in primerange(D+1,N):
            s=N%p
            if not 0<s<=D:
                continue
            for j in range(D+1):
                for b in range(1,s+1):
                    assert falling(b-1,j)*falling(N-b,D-j)%p==0
                assert (falling(N-1-D+j,j)%p==0)==(j>D-s)
            count+=1
    print('96 identities on entire grids;',count,'prime checks')


if __name__=='__main__':
    run()
