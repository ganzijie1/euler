"""Construct integral relations with direct checks in the original coordinates."""
from math import lcm,log
from fractions import Fraction
from flint import fmpz_mat,arb,ctx
from verify_gamma_jacobi_newtonrank import run


def find(n):
    cols,cost = run(n,True)
    m = len(cols)
    rows = list(zip(*cols))
    A = rows.pop()
    S = rows.pop()
    B = [row for row in rows if any(row)]
    L = lcm(*(x.denominator for x in A))
    C = list(zip(*B,[int(x*L) for x in A]))
    C.append((0,)*len(B)+(-L,))
    heights = [max(1,(1<<(3*n))*x.numerator//x.denominator) for x in cost]
    scale = 1<<(7*n)
    data = [[int(v)*scale for v in c]+[h if j==i else 0 for j,h in enumerate(heights)]
            for i,c in enumerate(C)]
    red = fmpz_mat(data).lll()
    pairs = []
    for row in red.tolist():
        if any(row[:len(B)+1]):
            continue
        z = [int(v)//h for v,h in zip(row[len(B)+1:],heights)]
        assert all(sum(x*y for x,y in zip(z,b))==0 for b in B)
        a = sum(x*y for x,y in zip(z,A))
        assert a.denominator==1
        t = sum(z)
        if not (t or a):
            continue
        size = sum(abs(x)*y for x,y in zip(z,cost))
        err = abs(int(S[0])*t*arb.const_euler()-int(a))
        assert err<arb(size.numerator)/size.denominator/(n+1)
        pairs.append((size,t,int(a),err))
    pairs.sort(key=lambda r:r[0])
    fst = pairs[0]
    snd = next(v for v in pairs if v[1]*fst[2]!=v[2]*fst[1])
    print(n,m,len(pairs),[(round(log(v[0])/n,4),round(float(v[3].log()/n),4))
                          for v in (fst,snd)],flush=True)


if __name__=="__main__":
    ctx.prec=4096
    for n in (32,40,48,60,72,90,100,120,144,160):
        find(n)
