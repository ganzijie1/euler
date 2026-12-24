"""Test Lucas blocks for the endpoint polynomials."""
from flint import fmpq as Q,fmpq_series as S,ctx,fmpz_poly as Poly
from math import comb,factorial

def test(N=180):
    ctx.cap=2*N+1
    G=1-1/S([Q(1,i+1) for i in range(ctx.cap)])
    s=[Q(0)]
    for i in range(1,ctx.cap):
        s.append(s[-1]+G[i]/i)
    tested=0
    upper=0
    primes=[p for p in range(5,N+1) if all(p%k for k in range(2,p) if k*k<=p)]
    for n in range(1,N+1):
        P=Poly([0]+[(-1)**(n-1-j)*comb(n-1,j)*comb(n+j,j) for j in range(n)])
        assert P(1)==n
        v=P**2
        x=sum(v[j]*s[j] for j in range(2*n+1))/n**2
        if not n&(n-1):
            assert int(x.q&-x.q)==2*n**3*4**n
        for p in primes:
            k,r=divmod(n,p)
            if k and 2*r>p+2*k+1 and 2*n<(2*k+2)*(p-1):
                residue=p**(2*k+1)*x+Q(comb(2*k,k)**2,2*k*factorial(2*k))-Q(comb(2*k,k)**2,factorial(2*k+1)*r**3)
                assert residue.p%p==0 and residue.q%p,(p,k,r,n)
                upper+=1
            if k==0 or r==0 or 2*n>=(2*k+1)*(p-1):
                continue
            residue=p**(2*k+1)*x+Q(comb(2*k,k)**2,2*k*factorial(2*k))
            assert residue.p%p==0 and residue.q%p,(p,k,r,n)
            tested+=1
    print(tested,upper,"prime cases passed")

if __name__=="__main__":
    test()
