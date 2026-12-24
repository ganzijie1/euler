from flint import fmpq, fmpq_mat
from math import factorial as fac
from mpmath import mp
from verify_gamma_bessel_five import step
M=fmpq_mat([[5,-4,5,-8],[-4,9,-8,9],[4,-16,13,-12],[-4,25,-19,16]])
def real(q):
    return mp.mpf(int(q.p))/int(q.q)
for n in range(1,151):
    if n>1:
        M=step(n-1)*M
    assert M.det()==-1
    h=sum(fmpq(1,j) for j in range(1,n+1))
    for i in range(4):
        assert (M[i,3]+4*h*M[i,0]).q==1
    if n not in [1,5,20,60,150]:
        continue
    P=(fac(2*n)//fac(n))**2
    mp.dps=2*len(str(P))+80
    H=[mp.zero]
    for j in range(1,5*n+151):
        H.append(H[-1]+mp.one/j)
    I=mp.besseli(0,2)
    E=mp.besselk(0,2)/I
    R=mp.euler+E
    ratios=[]
    c=mp.besseli(0,1)*(mp.besselk(0,1)/mp.besseli(0,1)-E)/2
    for i in range(4):
        residue=mp.zero
        for j in range(3*n+100):
            r=n+1+j
            q=(mp.mpf(fac(r-1))/(fac(j)*fac(r+n)))**2
            residue+=q*r**i*(2*(H[r+n]-H[r-1]+H[j]-R)-mp.mpf(i)/r)
        actual=real(M[i,3])+2*R*real(M[i,0])-real(M[i,1])/I
        assert abs(actual-residue)*P<mp.mpf('1e-55')
        ratios.append(float(actual*P*mp.mpf(n)**(2-i)/c))
    print(n,ratios,flush=True)
