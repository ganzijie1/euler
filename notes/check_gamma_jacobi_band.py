"""Exact weighted projection of the binomial band onto a certified subspace."""
from math import comb, lcm, sqrt
from fractions import Fraction
from flint import fmpz_mat
from gamma_jacobi_log import search

def compute(n):
    h=next(i for i in range(1,n+1) if i**5>=n**3)
    assert 3*h<=n
    ms=range(h,n-h+1)
    rows=search(n,True,h,n-h,graph=True)
    den=lcm(*range(1,2*n+1))
    scale=den*n**(2*n)
    mul=(n-1).bit_length()**3
    gram={}
    for k in range(2*h,2*n-2*h+1):
        full=den//(k*comb(2*n,k))
        assert full*k*comb(2*n,k)==den
        part=sum((-1)**j*comb(2*n-k,j)*(den//(j+k))*
                 ((2*h)**(j+k)-h**(j+k))*n**(2*n-j-k)
                 for j in range(2*n-k+1))
        assert 0<part<full*n**(2*n)
        gram[k]=(-1)**k*(full*n**(2*n)*mul-(mul-1)*part)
    mat=fmpz_mat([[gram[i+j] for i in ms] for j in ms])
    basis=fmpz_mat([v for _,_,_,v in rows])
    bg=basis*mat
    g=bg*basis.transpose()
    target=fmpz_mat([[(-1)**j*comb(n,j) if j<=2*h else 0 for j in ms]])
    v=bg*target.transpose()
    size=(target*mat*target.transpose())[0,0]
    keep=[i for i in range(len(rows)) if g[i,i]<=n*n*scale]
    if not keep:
        print(n,h,0,len(rows),"no qualifying basis vector",flush=True)
        return
    gs=fmpz_mat([[g[i,j] for i in keep] for j in keep])
    vs=fmpz_mat([[v[i,0]] for i in keep])
    z=gs.solve(vs)
    assert gs*z==vs
    proj=(vs.transpose()*z)[0,0]
    rat=Fraction(int(proj.p),int(proj.q)*int(size))
    assert 0<=rat<=1
    assert rat<1
    print(n,h,len(keep),len(rows),sqrt(1-rat),flush=True)

if __name__=="__main__":
    for n in (37,53,67,83,101,127):
        compute(n)

