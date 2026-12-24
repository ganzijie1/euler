from math import comb
from random import Random
from sympy import primerange
from sympy import Matrix


def local_coefficients(q,r):
    modulus=q**(2*r)
    target=modulus//q
    A=[sum(pow(t,-j-1,modulus) for t in range(1,q))*(-q)**j %modulus for j in range(2*r)]
    assert A[-1]==A[-2]==0
    H=[0]*(2*r)
    for i in range(2*r-2,0,-1):
        H[i]=A[i-1]*pow(i,-1,modulus)%modulus
        for j in range(i):
            A[j]=(A[j]-comb(i,j)*H[i])%modulus
    assert not any(A) and not any(H[1::2])
    coeff=[(2*q-1-q**(j+1))*H[j]//q%target for j in range(2,2*r,2)]
    assert all(c%q**(2*i+1)==0 for i,c in enumerate(coeff))
    return coeff


def test(q,r):
    modulus=q**(2*r)
    target=modulus//q
    coeff=local_coefficients(q,r)
    random=Random(10*q+r)
    N=10
    partial=[0]
    for j in range(1,q*q*N+1):
        partial.append((partial[-1]+(pow(j,-1,modulus) if j%q else 0))%modulus)
    mat=[]
    for _ in range(r):
        w=[0]+[random.randrange(-100,101) for i in range(N)]
        z=sum(c*((2*q-1)*partial[q*j]-q*partial[q*q*j]) for j,c in enumerate(w))
        assert z%q==0
        z=z//q%target
        M=[sum(c*j**k for j,c in enumerate(w)) for k in range(2,2*r,2)]
        assert (z-sum(b*y for b,y in zip(coeff,M)))%target==0
        mat.append([z]+M)
    assert Matrix(mat).det()%target==0


if __name__=='__main__':
    count=0
    for r in range(2,9):
        for q in primerange(2*r+4,60):
            test(q,r)
            count+=1
    print(count,'passed')
