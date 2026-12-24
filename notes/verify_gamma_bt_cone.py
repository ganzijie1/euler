from math import comb, gcd, lcm, log
from fractions import Fraction
from random import Random
from flint import fmpz_mat, fmpq_poly
from verify_gamma_bt_glue import columns, evaluate, h, value
from verify_gamma_dickmanrecipbinet import interpolant


def aggregate(n):
    level = (n+4).bit_length()
    total = fmpq_poly()
    for i in range(1,n+5):
        rows = [fmpq_poly([1])] + [fmpq_poly() for _ in range(4)]
        for j in range(1,n+5):
            if i == j:
                continue
            factor = fmpq_poly([i*i,-i*i*j*j],i*i-j*j)
            rows = [r*factor+(rows[k-1] if k else 0) for k,r in enumerate(rows)]
        diff = h(2*i)-h(i)
        total += rows[4]*fmpq_poly([diff.numerator],diff.denominator)
    coeffs = [Fraction(int(x.p),int(x.q)) for x in total.coeffs()]
    return value(coeffs,level)+(comb(n+4,4)-1)*h(2**level)


def certificate(n, count):
    data = columns(n,(n+4).bit_length())
    keys = list(data)
    Random(n).shuffle(keys)
    keys = keys[:count]
    vals = [data[k] for k in keys]
    offset = aggregate(n)
    d = lcm(offset.denominator,*(x.denominator for x in vals))
    reduced, transform = fmpz_mat([[d]]+[[int(x*d)] for x in vals]).hnf(transform=True)
    g = int(reduced[0,0])
    scale = g//gcd(g,int(offset*d))
    start = [-int(x)*(int(offset*d)*scale//g) for x in transform.tolist()[0][1:]]
    lattice = fmpz_mat([row[1:] for row in transform.tolist()[1:]]).lll()
    radius = [sum(abs(int(x)) for x in row)//2+1 for row in lattice.transpose().tolist()]
    coords = fmpz_mat([[x-y for x,y in zip(radius,start)]])*lattice.inv()
    rounded = [round(Fraction(int(x.p),int(x.q))) for x in coords.tolist()[0]]
    weights = [x+int(y) for x,y in zip(start,(fmpz_mat([rounded])*lattice).tolist()[0])]
    assert min(weights)>0
    level = (n+4).bit_length()
    table = {i:h(2*i)-h(i) for i in range(1,n+3)}
    for pair,x in zip(keys,vals):
        assert x == evaluate([i for i in table if i not in pair],table,level)
    a = sum(c*x for c,x in zip(weights,vals))+scale*offset
    assert a.denominator==1
    b = sum(weights)+scale*comb(n+4,4)
    assert b < 20**n
    print(n,count,scale,round(log(b)/n,5),b,a,flush=True)
    return scale,dict(zip(keys,weights))


def check_fraction():
    a,q = 92269152346335642824,159852127994613286515
    lower = value(interpolant(64),7)
    upper = lower+Fraction(8,9**64)
    assert Fraction(249826,10**8)<(lower*q-a)*q<(upper*q-a)*q<Fraction(249827,10**8)
    for k in range(40):
        assert int(lower)==int(upper)
        j = int(lower)
        if k == 38:
            assert j == a//q and a%q == 0
        elif k == 39:
            assert j == 399
        else:
            a,q = q,a-j*q
        lower,upper = 1/(upper-j),1/(lower-j)


if __name__=='__main__':
    check_fraction()
    for n in [8,12,16,20,24,32]:
        certificate(n,2*n)
