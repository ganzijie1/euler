"""Check overlap and multiplication for the test field Q(sqrt(2))."""
from flint import fmpq, fmpz
from sympy import primerange


def check(k):
    X=1<<k
    H=fmpq(0)
    g=[0]
    for j in range(1,4*X+1):
        H+=fmpq(1,j)
        g.append(H-fmpq(1,2*j))
    def R(j):
        return g[X]-k*(g[2*j]-g[j])
    blocks=[]
    for start in (X, X+X//2,2*X-7):
        norms=[]
        for n in range(start,start+8):
            r=R(n)
            # Norm of r.q*(sqrt(2)-r).
            N=abs(r.p**2-2*r.q**2)
            assert N.gcd(r.q)==1
            for p in primerange(n,2*n):
                assert r.q%p==0 and N%p
            for m,M in norms:
                gap=r-R(m)
                s,t=gap.p,gap.q
                # Common odd factors on equal branches divide s.
                # Opposite branches force s^2-8*t^2 to vanish.
                common=M.gcd(N)
                while common%2==0:
                    common//=2
                assert (s*(s*s-8*t*t))%common==0
            norms.append((n,N))
        for i,(_,N) in enumerate(norms):
            # Check that each column has an odd prime unique to it.
            others=fmpz(2)
            for j,(_,M) in enumerate(norms):
                if i!=j:
                    others*=M
            w=N
            while (v:=w.gcd(others))!=1:
                w//=v
            assert w>1
        blocks.append(len(norms))
    print(k,blocks)


if __name__=='__main__':
    for k in range(6,11):
        check(k)
