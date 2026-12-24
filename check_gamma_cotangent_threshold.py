from flint import fmpz_mat
from math import gcd


def matrix(P,A):
    rows=[r for r in range(1,P-A) if gcd(r,P)==1]
    cols=[b for b in range(1,A+1,2) if gcd(b,P)==1]
    pos={r:i for i,r in enumerate(rows)}
    mat=fmpz_mat(len(cols),len(rows))
    for j,b in enumerate(cols):
        for t,w in [(b,2*b),(2*b,-2*b),((P-b)//2,P)]:
            t%=P
            if 2*t>P:
                t=P-t
                w=-w
            if t in pos:
                mat[j,pos[t]]+=w
    return mat,cols


def first(P):
    lo,hi=P//2,P-1
    while hi-lo>1:
        a=(hi+lo)//2
        mat,cols=matrix(P,a)
        if mat.rank()<len(cols):
            hi=a
        else:
            lo=a
    mat,cols=matrix(P,hi)
    ker,n=mat.transpose().nullspace()
    support=[b for i,b in enumerate(cols) if ker[i,0]]
    print(P,hi,round(hi/P,6),n,support[:20],flush=True)


if __name__=='__main__':
    for P in (25,49,121,125,169,289,343,361,529,625,841,961):
        first(P)
