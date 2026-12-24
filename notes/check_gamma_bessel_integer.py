"""Rational arithmetic checks for Bessel compression."""
from flint import fmpq as Q, fmpq_mat as Mat
from math import factorial


def matrices(n,d):
    s=[(i,j) for i in range(1,n+1) for j in range(d)]
    def f(i,k):
        return Q((-1)**k*factorial(k),i**(k+1)) if k>=0 else Q(0)
    C=Mat([[f(i+j,k+l) for j,l in s] for i,k in s])
    G=Mat([[i*j*f(i+j-1,k+l)+(j*k+i*l)*f(i+j-1,k+l-1)+k*l*f(i+j-1,k+l-2)
            for j,l in s] for i,k in s])
    r=Mat([[f(i,k)] for i,k in s])
    return C,G,r


def run(n,d):
    C,G,r=matrices(n,d)
    v=C.solve(r)
    A=C.solve(G)
    poly=A.charpoly()
    assert poly.denom()==1
    assert abs(poly[0])==factorial(n)**(2*d)*(factorial(2*n)//factorial(n)**2)**(d*d)
    assert (r.transpose()*v)[0,0]==2*d*sum(Q(1,i) for i in range(1,n+1))
    for j in range(1,d*n+2):
        v=A*v
        value=(r.transpose()*v)[0,0]
        assert value.q==1,(n,d,j,value)
        if j==1 and d<=2:
            m=n*(n+1)
            assert value==2*(m if d==1 else m*m+2*m)


if __name__=='__main__':
    for d in [1,2,3]:
        for n in range(1,13):
            run(n,d)
        print('verified multiplicity',d)
