from math import comb
from flint import nmod_mat, arb, ctx
from sympy import primerange


def rank_test(m):
    p = 1000000007
    d = m // 10
    a = 2*m-d
    g = [1]+[0]*m
    for k in range(1, m+1):
        h = pow(2*k*(2*k+1)*comb(2*k,k), -1, p)
        v = 1
        for j in range(k,-1,-1):
            g[j] = (g[j]+(-1)**(j+1)*h*v) % p
            v = v*(k+j)//(k-j+1)
    assert (g[0]+2*sum(g[1:]))%p == 1
    rows = [[g[q-n] if q-n<=m else 0 for n in range(a,2*m+1)]
            for q in primerange(2*m+1,3*m+1)]
    r = nmod_mat(rows,p).rank()
    print(m,len(rows),d+1,r,flush=True)
    assert r == min(len(rows),d+1)


if __name__=='__main__':
    ctx.prec=128
    t=arb(19)/10
    k=(t+1)*(t+1).log()-(t-1)*(t-1).log()-2+t*(t/2).log()-arb(78).log()/10
    assert k>arb(649)/1000
    print(k)
    for m in [31,63,127,255,511,1023,2047]:
        rank_test(m)
