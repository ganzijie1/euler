from gamma_gregory_precondition import basis
from flint import fmpq_series,fmpq,ctx,fmpq_poly,fmpz_poly
from sympy import Poly,Symbol
from math import comb

def primitive(c):
    n=len(c)
    ctx.cap=n
    A=fmpq_series([fmpq(1,i+1) for i in range(n)])
    Q=fmpq_series([(-1)**j*sum(int(a)*comb(i,j) for i,a in enumerate(c)) for j in range(n)])/A
    u=fmpq_poly([Q[n-1-i] for i in range(n)])
    F=-u.integral()
    assert not F(1)
    return F.numer()
def positive(F):
    if not F(1) and not F(0):
        t=fmpz_poly([0,1])
        F=F//(t*(1-t))
    if F(0)<=0 or F(1)<=0:return False
    return not Poly.from_list([int(a) for a in F][::-1],gens=Symbol('x')).intervals(inf=0,sup=1)
def run(n):
    T,Z,S,C=basis(n)
    rows=C.tolist()
    for j,vec in enumerate(rows):
        if not Z[j,0] or vec[-1]:continue
        f=primitive(vec)
        sign=1 if f[1]>0 else -1
        if not positive(f*sign):continue
        c=[sign*int(x) for x in vec]
        H=Poly.from_list(c[::-1],gens=Symbol('x'))
        roots=[z for z,m in H.intervals(sup=0) if z[0]<0 and m%2]
        if not roots:continue
        print(n,j,len(roots),int(Z[j,0])*sign,int(S[j,0])*sign,c,flush=True)
        return
if __name__=='__main__':
    for n in (30,40,50,60,72,80):run(n)
