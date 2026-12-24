from verify_gamma_bernoulli_oddrational import gram
from flint import arb, ctx, fmpq_mat
from math import lcm


def check(n):
    G = gram(n,third=True,fifth=True)
    T = fmpq_mat([row[:2] for row in G.tolist()[:2]])
    B = fmpq_mat([row[2:4] for row in G.tolist()[:2]])
    C = -T.inv()*B
    assert T*C == -B
    Q = lcm(*(int(x.q) for row in C.tolist() for x in row))
    result = []
    for j,p in enumerate((3,5)):
        s,a = C[0,j],C[1,j]
        err = arb(a)-arb(s)*arb.const_euler()-arb(p).log()
        assert not err.contains(0)
        result.append((round(float(arb(s)*2*arb(n).log()/arb(p).log()),6),
                       round(float(err*n**2*arb(n).log()),7)))
    return Q.bit_length(),result


if __name__=='__main__':
    ctx.prec=160
    for n in (27,39,51,63,75,87,99,111,123,147):
        print(n,*check(n),flush=True)
