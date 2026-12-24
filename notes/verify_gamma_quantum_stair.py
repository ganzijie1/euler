"""Symbolic adjacent matrices and finite tests for both parameter steps."""
from sympy import symbols, Matrix, diag, cancel, factor, Poly as SPoly
from math import factorial
from flint import fmpq_mat
from verify_gamma_quantum_explicit import check,x

j,h=symbols('j h')


def leading(n,k):
    def W(s,t,u,v):
        return Matrix([[1,0,t],[s,u,s*t-1],[s*s,v,s*s*t-2*s]])
    a=W(n+1,0,0,-1)
    b=W(n,-2/n+1/(k+1)-2,0,0)*(n*n*(k+1))
    b[:,1]=Matrix([0,1,2+(n-k)**2-k**2])
    return a,b


def step(delta):
    a,b=leading(j,h)
    c,d=leading(j+1,h+delta)
    rho=(j+1)**2/(h+1)**delta
    e=Matrix([[1,0,2/(j+1)+delta/(h+1)],[0,0,0],[0,0,1]])
    f=diag(0,delta*rho,0)
    v=((c*e+d*e+c*f)*a.inv()-c*e*a.inv()*b*a.inv()).applyfunc(cancel)
    assert cancel(v.det()-rho)==0
    return v.adjugate().applyfunc(cancel)


def full(n,k):
    q,p,t=check(n,n-k-1)
    rows=[]
    for _ in range(3):
        rows.append([a(1)*factorial(n) for a in [q,p,t]])
        q,p,t=x*q.derivative()+q,x*p.derivative()-x*(p-q),x*t.derivative()+t-q
    mat=fmpq_mat(rows)
    return mat.inv()*mat.det()


if __name__=='__main__':
    for delta in range(2):
        m=step(delta)
        entries=[SPoly(cancel(e*(h+1)**(2*delta)),j,h,domain='ZZ') for e in m]
        assert max(f.total_degree() for f in entries)<=5
        assert max(sum(abs(c) for c in f.coeffs()) for f in entries)<=300
        print('coefficient bound',max(sum(abs(c) for c in f.coeffs()) for f in entries),flush=True)
        for n in range(2,11):
            for k in range(n):
                u=full(n,k)
                v=full(n+1,k+delta)
                s=u.inv()*v
                assert all(str(s[a,b])==str(m[a,b].subs({j:n,h:k})) for a in range(3) for b in range(3))
        print('passed',delta,flush=True)
