from math import lcm
from flint import arb, ctx, fmpq as Q
from check_gamma_binary_jump import moments


def phase(d,L):
    h = d.bit_length()-1
    n = 1<<h
    c = 4*n
    s = (d//3-1)//2*2+1
    S = sum(Q.bernoulli(m)*(1<<d)/(m*n**m)
            for m in range(2,2*s+1,2))
    num = 0
    for x in moments(d-c,c):
        num = -c*num+x
    Z = L*(S+h*Q(num,c**c))
    den = int(Z.denominator)
    assert den & (den-1) == 0
    assert den.bit_length()-1 == c*(h+2)-h-((h & -h).bit_length()-1)-int(d%2==0)
    return Z


def norm(x):
    return abs(x-(x+Q(1,2)).floor())


def check(limit=80):
    ctx.prec = 10*limit
    L, prev, hits = 1, None, []
    for d in range(1,limit+1):
        u = 2*lcm(L,d)//L
        L *= u//2
        if d < 8:
            continue
        Z = phase(d,L)
        h = d.bit_length()-1
        n = 1<<h
        prefix = sum(Q(1,j) for j in range(1,n+1))-Q(1,2*n)
        prefix -= h*sum(Q(1,j<<j) for j in range(1,d+1))
        integer = (L<<d)*prefix
        assert integer.denominator == 1
        err = arb(Z+integer)-(L<<d)*arb.const_euler()
        assert err > 0, (d,err)
        if err > arb(1)/2:
            print("wrap", d, float(err))
        if prev is not None and u*prev+norm(Z) > Q(9,10):
            hits.append(d-1)
        prev = norm(Z)
    print(len(hits), "above 0.9, last hits",hits[-6:])


if __name__ == "__main__":
    check()
