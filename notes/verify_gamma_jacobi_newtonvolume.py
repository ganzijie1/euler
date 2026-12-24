"""Certified determinant obstruction from the primitive volumes of two row lattices."""
from flint import fmpz_mat,arb,ctx
from verify_gamma_jacobi_newtonrank import run


def volume(cols):
    M = fmpz_mat(cols)
    rank = M.rank()
    # Here zero columns have been omitted and all others are independent.
    assert rank==M.ncols()
    h = M.hnf()
    index = 1
    for j in range(rank):
        index *= h[j,j]
    gram = (M.transpose()*M).det()
    assert index>0 and gram>0 and gram%(index*index)==0
    return gram//(index*index),index


def check(n):
    cols = run(n)
    rows = list(zip(*cols))
    A = rows.pop()
    S = rows.pop()
    B = [row for row in rows if any(row)]
    m = len(cols)
    u,i = volume(list(zip(*B)))
    v,j = volume(list(zip(*B,[1]*m,A)))
    assert j%i==0
    lb = (arb(u)/v).sqrt().sqrt()/arb(m).sqrt()
    print("index bits",(j//i).bit_length(),"log lower / n",float(lb.log()/n),
          "excludes .20",bool(lb>(arb(n)/5).exp()),flush=True)


if __name__=="__main__":
    ctx.prec=120
    for n in (60,90,120,160,240,320):
        check(n)
