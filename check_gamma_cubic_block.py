from flint import fmpz_mat
from math import gcd,comb


def block(kmax, width, mask=None):
    if mask is None:
        mask=[(-1)**t*comb(4,t) for t in range(5)]
    order=len(mask)-1
    coords = {}
    def idx(k,i):
        d=gcd(k,i)
        return coords.setdefault((k//d,i//d),len(coords))
    equations = []
    for k in range(1,kmax+1):
        for i in range(1,k*width-order,2):
            equations.append([idx(k,i+t) for t in range(order+1)])
    base = [idx(1,i) for i in range(1,width)]
    mat=fmpz_mat(len(equations),len(coords))
    for r,eq in enumerate(equations):
        for t,j in enumerate(eq):
            mat[r,j]=mask[t]
    r=mat.rank()
    ext=fmpz_mat(len(equations)+len(base),len(coords))
    for i,eq in enumerate(equations):
        for j in eq:
            ext[i,j]=mat[i,j]
    for i,j in enumerate(base):
        ext[len(equations)+i,j]=1
    print(kmax,width,len(coords),r,ext.rank(),flush=True)
    if order==4:
        assert ext.rank()-r==4
    if order==8:
        assert ext.rank()-r==6


if __name__=='__main__':
    block(12,10)
    block(12,14,[1,-16,76,-176,230,-176,76,-16,1])
