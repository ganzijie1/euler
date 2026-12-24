"""Exact lattice extraction, LLL bounds checked by determinant and dual norms."""
from math import factorial, comb, gcd
from flint import fmpz_mat, fmpq, fmpz
from verify_gamma_quantum_explicit import check,x


def basis(J,h):
    q,p,t = check(J,J-h-1)
    C = sum(fmpq(2,j) for j in range(1,J+1))+sum(fmpq(1,j) for j in range(1,h+1))
    mat=[]
    for _ in range(3):
        mat.append([int(f(1)*factorial(J)) for f in [q,p,t-C*q]])
        q,p,t=x*q.derivative()+q,x*p.derivative()-x*(p-q),x*t.derivative()+t-q
    B=fmpz_mat(mat)
    K=[int(B.inv()[2,j]) for j in range(3)]
    U=[int(B[i,0]) for i in range(3)]
    assert gcd(*K)==gcd(*U)==1
    assert [sum(K[i]*B[i,j] for i in range(3)) for j in range(3)]==[0,0,1]
    return K,U,C


def certificate(J,h,r):
    K,U,C=basis(J,h)
    a,d=(r-C).p,(r-C).q
    A=fmpz_mat([[d*int(i==j)+a*U[i]*K[j] for j in range(3)] for i in range(3)])
    assert A.det()==d**3
    R=A.lll()
    assert abs(R.det())==d**3
    for i in range(3):
        inner=sum(R[i,j]*U[j] for j in range(3))
        assert all((d*R[i,j]-a*inner*K[j])%(d*d)==0 for j in range(3))
    dual=R.inv()
    low=1/max(d*sum(abs(dual[i,j]) for i in range(3)) for j in range(3))
    high=min(fmpq(max(abs(R[i,j]) for j in range(3)),d) for i in range(3))
    assert 0<low<=high
    return low,high,d


if __name__=='__main__':
    for J in [8,12,16,20,24,32,40,48,64,80]:
        l,u,d=certificate(J,J//2,fmpq(0))
        print(J,d.bit_length(),float(l),float(u),flush=True)
