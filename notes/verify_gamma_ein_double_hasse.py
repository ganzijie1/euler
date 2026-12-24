from flint import fmpq, fmpq_poly
from math import comb, factorial
def calc(j,N):
    A=[fmpq(0)]*(N+1)
    for k in range(1,N//j+1):
        c=fmpq((-1)**(k-1),k*factorial(k))
        for n in range(N+1-j*k):
            A[j*k+n]+=c*(-1)**n*comb((j-2)*k+n-1,n)
    return fmpq_poly(A)
def residue(x,p):
    return int(x.p)*pow(int(x.q),-1,p)%p
def check(p):
    D=p+2
    N=p*(D+1)-1
    F=calc(3,N)
    G=calc(4,N)
    log=fmpq_poly([0]+[fmpq((-1)**(i-1),i) for i in range(1,N+1)])
    V=5*(4*F-3*G-2*log)-3
    B=1+F+G+fmpq_poly([0,1])
    W=[B]
    for a in range(D):
        W.append((W[-1]*V).truncate(N+1))
    for l in range(D+1):
        for n in range(p):
            assert residue(p**l*W[D][p*l+n],p)==residue((-10)**l*comb(D,l)*W[D-l][n],p)
    return N+1

if __name__=='__main__':
    print(sum(check(p) for p in (3,5,7,11,13,17,19)))
