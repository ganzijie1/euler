from flint import fmpq_poly,fmpq
from math import factorial,comb
from verify_gamma_ein_double_hasse import residue
def trace(m,N):
    x=fmpq_poly([0,1])
    a,b=fmpq_poly([2]),x
    v=fmpq_poly()
    for k in range(1,N//m+1):
        v+=((2*m+1-m*b)*x**(m*k)*fmpq((-1)**(k-1),k*factorial(k))).truncate(N+1)
        a,b=b,x*(b-a)
    if m>=2:
        assert all((v[i]*factorial(i)).q==1 for i in range(N+1))
    return v

def check(m,p):
    d=p+1
    N=m*p*d+p-1
    v=trace(m,N)+1
    A=[fmpq_poly([1])]
    for j in range(d):
        A.append((A[-1]*v).truncate(N+1))
    for j in range(d+1):
        for i in range(p):
            lhs=residue(p**(2*j)*A[-1][m*p*j+i],p)
            rhs=residue((-(2*m+1))**j*comb(d,j)*A[d-j][i],p)
            assert lhs==rhs,(m,p,i,j)
    return p*(d+1)

if __name__=='__main__':
    print(sum(check(m,p) for m in range(1,6) for p in (5,7,11)),flush=True)
