from math import lcm
from flint import fmpq, ctx, arb
from sympy import prevprime, integer_nthroot
from check_gamma_mixed_short import build


def check(j):
    h=int(integer_nthroot(j*j,3)[0])
    a,b,c=build(j-h,h)
    p=int(prevprime(j+1))
    M=2*lcm(*range(1,j+1))
    half=fmpq(1,2)
    correction=fmpq(0)
    coeff=[fmpq.bernoulli(2*k)/(2*k) for k in range(1,j+1)]
    for n,w in c.items():
        z=fmpq(0)
        for u in reversed(coeff):
            z=(z+u)/(n*n)
        correction+=w*z
    residue=(M//p*(sum(w for n,w in c.items() if n>p)+c[p]*pow(2,-1,p))
             +(M*correction+half).floor())%p
    ctx.prec=M.bit_length()+128
    actual=(M*arb.const_euler()+arb(1)/2).floor().unique_fmpz()
    assert actual is not None and residue==actual%p
    print(j,p,residue,flush=True)


if __name__=='__main__':
    for j in (127,128,169,211,243,256,289,343,509,512):
        check(j)
