"""Exact norm of the zeroth Mellin functional on a span of short vectors."""
from fractions import Fraction as Q
from math import comb, lcm, sqrt
from flint import fmpz_mat, fmpz_poly
from gamma_jacobi_log import search


def projection(p):
    h=(p-3)//8
    rows=search(p,True,h,p-h,graph=True)
    ms=range(h,p-h+1)
    fourier=[]
    for m in ms:
        f=fmpz_poly([1,1])**(2*m)*fmpz_poly([1,-1])**(2*(p-m))
        fourier.append([f[j] for j in range(2*p+1)])
    chosen=[w for b,s,a,w in rows if b<=1]
    assert chosen
    W=fmpz_mat(chosen)
    C=W*fmpz_mat(fourier)
    G=C*C.transpose()
    den=lcm(*(m*comb(p,m) for m in ms))
    v=W*fmpz_mat([[(-1)**m*(den//(m*comb(p,m)))] for m in ms])
    assert all(int(G[i,i])<=16**p for i in range(len(chosen)))
    solution=G.solve(v)
    value=(v.transpose()*solution)[0,0]
    score=Q(int(value.p)*16**p,int(value.q)*den**2)
    assert score>0
    print(p,len(chosen),len(rows),sqrt(score),flush=True)
    return score


if __name__=='__main__':
    for p in (29,43,61,83,101,127):
        projection(p)
