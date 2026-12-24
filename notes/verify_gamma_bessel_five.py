from flint import fmpz_poly as Poly, fmpq_mat as Mat
from itertools import combinations
from functools import lru_cache


def coeff(x):
    a=(x-2)*(x-1)*(2*x+1)*(2*x+3)*(8*x*x+8*x-45)
    b=-(x-1)*(2*x-3)*(2*x+3)*(2048*x**7-10240*x**6+2304*x**5+75264*x**4-169496*x**3+117384*x**2+22495*x-43722)
    c=2*(2*x-1)*(2*x+3)*(3072*x**8-9216*x**7-10368*x**6+61440*x**5-116600*x**4+134760*x**3-57961*x**2-17314*x+22122)
    return [a,b,c]


def P(n):
    return coeff(n+3)+[-v for v in reversed(coeff(-n-3))]


X=Poly([0,1])


def reduce(n,f):
    for i in (1,0):
        f=f-f[4+i]*((X-n-1)**2*(X+n)**2*X**i-X**2*(X+1)**i)
    assert f.degree()<4
    return [f[i] for i in range(4)]


@lru_cache(None)
def step(n):
    A=Mat([reduce(n+1,(X+n+1)**2*X**i) for i in range(4)])
    B=Mat([reduce(n,(X-n-1)**2*X**i) for i in range(4)])
    return A.inv()*B


def verify(n):
    T=Mat([[int(i==j) for j in range(4)] for i in range(4)])
    S=[0]*6
    for i,p in enumerate(P(n)):
        for j,(a,b) in enumerate(combinations(range(4),2)):
            S[j]+=p*(T[0,a]*T[1,b]-T[0,b]*T[1,a])
        if i<5:
            T=step(n+i)*T
    assert not any(S),(n,S)


if __name__=='__main__':
    for n in range(1,212):
        verify(n)
    print('211 exact matrix identities OK')
