from flint import fmpq as Q
from math import lcm,isqrt,comb,log
from sympy import primerange
from functools import lru_cache


@lru_cache(None)
def D(m):
    a=1
    x=Q(2,comb(4*m+2,2*m+1))*comb(4*m+2,m)
    for n in range(m+1,2*m+2):
        a=lcm(a,int(x.q))
        x*=Q((n+m+1)**2*(2*m+1-n),(n-m)**2*(2*m+2+n))
    return a


def solve(r,s,p):
    assert r.q%p!=0 and s.q%p!=0
    return -int(r.p*s.q)*pow(int(r.q*s.p),-1,p)%p


def run(M):
    H=[Q(0)]
    for k in range(1,2*M+2):
        H.append(H[-1]+Q(1,k))
    def a(m):
        return H[m]+H[2*m+1]/2
    S=D(M)
    A=S*a(M)
    bound=Q(S,(2*M+1)**2*comb(2*M,M)**2)
    for p in reversed(list(primerange(M+1,2*M+2))):
        m=(p-1)//2
        s=D(m)*a(m)
        u=solve(p*A,p*s,p)
        S+=u*D(m)
        A+=u*s
        bound+=Q(u*D(m),(2*m+1)**2*comb(2*m,m)**2)
    cutoff=isqrt(4*M+2)
    for p in primerange(cutoff+1,M+1):
        m=M//p*p
        b=lcm(D(m),D(m-1))*4*(m//p)*(2*m+1)
        s=b*(a(m-1)-a(m))
        assert s.q==p
        u=solve(p*A,p*s,p)
        A+=u*s
        bound+=Q(u*b,(2*m-1)**2*comb(2*m-2,m-1)**2)
    L=int(A.q)
    assert all(L%p for p in primerange(cutoff+1,2*M+2))
    print(M,log(S*L)/M,(log(int(bound.q))-log(int(bound.p)*L))/M,flush=True)


if __name__=='__main__':
    for M in [20,40,80,160,320,640]:
        run(M)
