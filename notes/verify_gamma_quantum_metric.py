"""Rational metric test. Bounds from exact dual rows and interval perturbation."""
from flint import arb, ctx, fmpq as Q, fmpz, fmpq_mat, fmpz_mat
from math import isqrt,lcm
from verify_gamma_quantum_shear import basis


def norm(a):
    return max(sum(abs(a[i,j]) for i in range(3)) for j in range(3))


def metric(J,h):
    D=J+h
    s=Q(J*J,D)
    c=1+Q(h*h,D*D)
    scale=Q(isqrt(isqrt(J*2**64)),2**16)
    return fmpq_mat([[1/scale,0,0],[0,scale,0],[s/scale,c*scale,1]])


def certificate(A):
    denom=lcm(*(int(u.q) for u in A.entries()))
    base=fmpz_mat(3,3,[int(u*denom) for u in A.entries()])
    assert base.det()==denom**3
    R=base.lll()
    assert abs(R.det())==denom**3
    assert all(u.q==1 for u in (R*base.inv()).entries())
    lower=1/(denom*norm(R.inv()))
    upper=min(max(Q(abs(R[i,j]),denom) for j in range(3)) for i in range(3))
    assert 0<lower<=upper
    return lower,upper


def test(J,h):
    K,U,C=basis(J,h)
    B=fmpq_mat([[U[i]*K[j] for j in range(3)] for i in range(3)])
    I=fmpq_mat([[int(i==j) for j in range(3)] for i in range(3)])
    m=metric(J,h)
    cost=norm(m.inv()*B*m)
    ctx.prec=int(cost.p).bit_length()+96
    g=arb.const_euler()
    r=g.lower().fmpq()
    delta=(g.upper().fmpq()-r)*cost
    assert 0<=delta<Q(1,2**60)
    lo,hi=certificate((I-C*B)*m)
    l,u=certificate((I+(r-C)*B)*m)
    print(J,h,*(round(float(x),5) for x in [lo,hi,l/(1+delta),u*(1+delta)]),flush=True)


if __name__=='__main__':
    for J in [8,16,32,48,64,80]:
        for h in [0,J//2,J-1]:
            test(J,h)
