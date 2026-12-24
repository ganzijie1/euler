from math import lcm
from fractions import Fraction as F
from check_gamma_inverse_one_repair import harmonic
from flint import arb,ctx

ctx.prec=500
scale=2**400
bottom=F(int((arb.const_euler()*scale).floor().unique_fmpz()),scale)
top=bottom+F(1,scale)


def check(d):
    v=harmonic(d)
    D=lcm(*range(1,d+1))
    def pair(m):
        x=D*m*v
        a=(x+F(1,2))//1
        return abs(x-a),m,a
    delta,m,j=min(pair(i) for i in range(1,d+1))
    assert 4*d**3*delta>=1 and d*delta<=1
    assert max(abs(top-v),abs(bottom-v))*D*d<F(1,8*d**3)
    print(d,D,m,j,float(delta),flush=True)


if __name__=='__main__':
    for d in range(4,17,2):
        check(d)
