from math import comb,prod,factorial,log
from flint import fmpz_poly,fmpz_mat
from sympy import primerange,factorint
def check(N,s):
    primes=list(primerange(2,N+1))
    D=len(primes)+s
    r=N-1-D
    assert r>=1
    Y=fmpz_poly([0,1])
    def fall(x,l):
        return prod((x-i for i in range(l)),start=fmpz_poly([1]))
    B=[(-1)**j*fall(Y-1,j)*fall(N-Y,D-j) for j in range(D+1)]
    A=[]
    for q in primes:
        v=[factorint(i+1).get(q,0) for i in range(N)]
        A.append([sum(v[j+k]*(-1)**k*comb(r,k) for k in range(r+1)) for j in range(D+1)])
    for u in range(s):
        A.append([f[u] for f in B])
    Z,d=fmpz_mat(A).nullspace()
    assert d
    g=[int(Z[j,0]) for j in range(D+1)]
    R=sum(x*f for x,f in zip(g,B))
    E=Y*(1-Y)**r*fmpz_poly(g)
    z=next(j for j in range(D+1) if R[j])
    assert z>=s
    L=fall(fmpz_poly([N-1]),D)[0]
    for a in range(1,N+1):
        assert L*E[a]==(-1)**(a-1)*comb(N-1,a-1)*R(a)
    assert R[z]%prod(q for q in primes if 2*q>N)==0
    for q in primerange(2,D+1):
        assert R[z]%q**sum(max(0,D//q**k-1-z) for k in range(1,D.bit_length()+1))==0
    tests=0
    for q in primes:
        if q*q<=N:continue
        h=N//q
        t=sum((-1)**(i-1)*comb(h,i)*i**(z+1) for i in range(1,h+1))
        assert t*R[z]%q==0
        assert (t!=0)==(h<=z+1)
        tests+=1
    return tests
if __name__=='__main__':
    print(sum(check(N,s) for N in (31,42,43,60,71,84,101) for s in (0,1,3,5)))
