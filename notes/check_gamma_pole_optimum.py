"""Exact tests of lattice conditions for tensor comparison matrices."""
from math import lcm
from sympy import Matrix,eye,Rational,kronecker_product,harmonic,Symbol

def tensor(v,k):
    return kronecker_product(*([v]*k)) if k else Matrix([[1]])

def check(a,b,M,d,h):
    c=Rational(a,b)
    J=lcm(b,*range(1,M+1))
    K=Matrix([[J//2,0],[c*J,-J//2]])
    mat=kronecker_product(tensor(K,h),eye(2**(d-h)))
    assert max(map(abs,mat))==(c*J)**h
    def shifted(x):
        E=tensor(Matrix([[1,0],[x,1]]),d)
        return E.inv()*mat*E
    assert shifted(c).is_diagonal()
    X=Symbol('X')
    assert max(f.expand().as_poly(X).degree() for f in shifted(X))==h
    for i in range(M+1):
        assert all(t.is_integer for t in shifted(harmonic(i)))

def test_real():
    c=Rational(3,5)
    J=60
    u=Matrix([[1,0],[c,1]])
    C=Matrix.zeros(4)
    C[0,3]=J**4
    T=tensor(u,2)*C*tensor(u.inv(),2)
    assert not C.is_diagonal()
    for i in range(7):
        g=tensor(Matrix([[1,0],[harmonic(i),1]]),2)
        assert all(v.is_integer for v in g.inv()*T*g)
    assert T[0,1]==-c*J**4

if __name__=='__main__':
    for a,b,M in [(3,5,6),(7,12,3),(8,13,10)]:
        for d in range(1,5):
            for h in range(1,d+1):
                check(a,b,M,d,h)
    test_real()
    print('30 tensor tests and one real comparison example verified')
