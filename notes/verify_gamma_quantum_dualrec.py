"""Obtain the rational transfer from two leading coefficients at infinity."""
from sympy import Matrix, symbols, cancel, factor
from verify_gamma_quantum_explicit import check,x,factorial
from flint import fmpq_mat


def top(n):
    def block(s,t,c1,c2):
        return Matrix([[1,0,t],[s,c1,s*t-1],[s**2,c2,s*s*t-2*s]])
    a=block(n+1,0,0,-1)
    b=block(n,-2-1/n,0,0)*n**3
    b[:,1]=Matrix([0,1,2+2*n-n**2])
    return a,b


def transfer(n):
    a,b=top(n)
    c,d=top(n+1)
    ratio=(n+1)**2/n
    e=Matrix([[1,0,2/(n+1)+1/n],[0,0,0],[0,0,1]])
    f=Matrix.diag(0,ratio,0)
    p=((c*e+d*e+c*f)*a.inv()-c*e*a.inv()*b*a.inv()).applyfunc(cancel)
    assert cancel(p.det()-ratio)==0
    return p,p.adjugate().applyfunc(cancel)


def full(n):
    q,p,t=check(n,0)
    second=-sum(q[j]*(-1)**j*factorial(j+2) for j in range(n+1))
    assert second==n*(3+2*n-n*n)
    rows=[]
    for _ in range(3):
        rows.append([a(1)*factorial(n) for a in [q,p,t]])
        q,p,t=x*q.derivative()+q,x*p.derivative()-x*(p-q),x*t.derivative()+t-q
    return fmpq_mat(rows)


if __name__=='__main__':
    n=symbols('n')
    p,s=transfer(n)
    print((n**2*s).applyfunc(factor))
    for j in range(2,42):
        f,g=full(j),full(j+1)
        a,b=f.inv()*f.det(),g.inv()*g.det()
        assert all(v.q==1 for v in a.entries())
        for r,t in [(g*f.inv(),p),(a.inv()*b,s)]:
            assert all(str(r[i,k])==str(t[i,k].subs(n,j)) for i in range(3) for k in range(3))
    print('40 exact transfers passed')
