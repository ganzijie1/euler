"""Small exact checks of Padé spaces, Taylor denominators and finite-place estimates."""
from math import lcm
from flint import fmpq, fmpq_poly, fmpz_mat, fmpq_mat


def check(m,D):
    r=m//(D+1)
    K=(D+1)*r
    H=lcm(*range(1,2*m+2))
    y=fmpq_poly([fmpq(1,2*m+1-2*j) for j in range(m+1)])
    basis=[(j,l) for j in range(D+1) for l in range(r+1)]
    Y=[y**j for j in range(D+1)]
    mat=fmpz_mat([[int(H**D*Y[j][i-l]) if i>=l else 0
                   for j,l in basis] for i in range(K)])
    ker,dim=mat.nullspace()
    assert dim>0
    z=fmpq_poly([0,1])
    col=next(c for c in range(dim) if any(ker[D*(r+1)+l,c] for l in range(r+1)))
    row=[fmpq_poly([ker[j*(r+1)+l,col] for l in range(r+1)]) for j in range(D+1)]
    assert row[-1]
    at=fmpq(25,4)
    val=fmpq(2,5)**(2*m+1)*y(at)
    samples=[]
    for i in range(D+5):
        mult=4**i*(2*lcm(*range(1,i+1)))**D
        assert all((c*mult).q==1 for p in row for c in p.coeffs())
        assert all(p.degree()<=r+i for p in row)
        S=sum(row[j]*Y[j] for j in range(D+1))
        assert all(S[l]==0 for l in range(K))
        samples.append([p(at) for p in row])
        q=mult*row[0](at)*4**(r+i)
        assert q.q==1 and (q.p*val.q*H**D)%(5**(2*K))==0
        # Divided total derivative, scaled by z(1-z), with the factor derivative removed.
        row=[(2*z*(1-z)*p.derivative()+((2*m+1)*j*(1-z)-2*i*(1-2*z))*p
              -((j+1)*row[j+1] if j<D else 0))/(2*(i+1)) for j,p in enumerate(row)]
    assert fmpq_mat(samples).rank()==D+1


for D in range(1,6):
    for m in range(2*(D+1),2*(D+1)+8):
        check(m,D)
print('40 exact tests')
