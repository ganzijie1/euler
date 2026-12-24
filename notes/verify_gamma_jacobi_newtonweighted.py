"""Projection index before choice of an integral main column."""
from math import gcd,lcm
from flint import fmpz_mat,arb,ctx
from verify_gamma_jacobi_newtonrank import run


def check(n):
    cols,cost = run(n,True)
    rows = list(zip(*cols))
    A = rows.pop()
    S = rows.pop()
    B = [row for row in rows if any(row)]
    m = len(cols)
    L = lcm(*(x.denominator for x in A))
    C = list(zip(*B,[1]*m,[int(x*L) for x in A]))
    H = fmpz_mat(C).hnf()
    r = len(B)
    assert H[r+1,r+1]>0
    g = H[r,r]*H[r+1,r+1]
    div = gcd(L,int(H[r,r+1]),int(H[r+1,r+1]))
    index = g//div
    def bound(scale):
        X = fmpz_mat([[int(x)*s for x in row] for row,s in zip(C,scale)])
        G = X.transpose()*X
        num = fmpz_mat([[G[i,j] for j in range(r)] for i in range(r)]).det()
        den = G.det()
        assert num>0 and den>0
        return (arb(num)/den).sqrt().sqrt()*arb(index*L).sqrt()
    exps = [x.denominator.bit_length()-x.numerator.bit_length() for x in cost]
    low = min(exps)
    # scaled widths are strictly larger than the reciprocals of the costs
    weighted = bound([1<<(e-low+1) for e in exps])/arb(2)**low
    plain = bound([1]*m)/arb(m).sqrt()
    print(n,index.bit_length(),float(plain.log()/n),float(weighted.log()/n),flush=True)


if __name__=="__main__":
    ctx.prec=128
    for n in (60,90,120,160,240,320):
        check(n)
