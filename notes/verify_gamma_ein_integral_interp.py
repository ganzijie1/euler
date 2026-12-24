from math import factorial,lcm
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from sympy import factorint


def moments(k,m):
    return [0 if n==0 or n%m else (-1)**(n//m-1)*factorial(n)//((n//m)*factorial(n//m))
            for n in range(k)]


def verify(D,k):
    cols = []
    for a in range(D+1):
        for j in range(D+1-a):
            z = [1,-j]
            for n in range(1,k-1):
                z.append(-j*z[-1]-2*a*n*z[-2])
            for r in range(D+1-a-j):
                cols.append([0 if n<r else factorial(n)//factorial(n-r)*z[n-r]
                             for n in range(k)])
    mat = Matrix(cols).T
    bound = abs(mat[:,:k].det(method='domain-ge'))
    assert bound
    H = hermite_normal_form(mat,D=bound)
    rhs2,rhs3 = Matrix(moments(k,2)), Matrix(moments(k,3))
    sol = H.inv()*Matrix.hstack(rhs2,rhs3,3*rhs2-2*rhs3)
    print(D,k,[factorint(lcm(*(int(c.q) for c in sol[:,j]))) for j in range(3)],flush=True)


if __name__=='__main__':
    for D,k in [(4,15),(5,21),(6,28),(7,36),(8,45),(9,55),(10,66)]:
        verify(D,k)
