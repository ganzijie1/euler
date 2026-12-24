"""Exact integral output lattices of the first adjacent frame."""
from math import gcd,lcm,prod,log
from sympy import factorint,primerange
from flint import fmpz_mat
from verify_gamma_jacobi_primeouter import build


def check(p,h):
    B,A=build(p,h,1)
    L=lcm(*(int(x.q) for x in A))
    C=[r+[int(a*L),1,0] for r,a in zip(B,A)]
    C.append([0]*len(B[0])+[-L,0,1])
    col=len(C[-1])-2
    H=fmpz_mat(C).hnf()
    z,a,b=int(H[col,col]),int(H[col,col+1]),int(H[col+1,col+1])
    assert z*b%p and 0<=a<b
    D=prod(primerange(p-h+1,p))
    assert z%D==0
    print(p,h,round(log(z*b)/p,4),factorint(z//D),a,b,flush=True)


if __name__=='__main__':
    for p in [47,61,79,101,127,149,181,211]:
        check(p,p//5-3)
