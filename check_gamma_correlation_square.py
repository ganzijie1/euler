"""Lower bounds at squared Fibonacci denominators."""
from flint import arb,ctx
from math import isqrt
from check_gamma_correlation_farey import separation


def test(bits):
    scale = 1<<(4*bits+40)
    ctx.prec = 4*bits+160
    g = int((arb.const_euler()*scale).floor().unique_fmpz())
    q,r = 1,2
    count = 0
    hits = [0]*3
    while q.bit_length()<=bits:
        if q>=2**32:
            count += 1
            y = q*q*g%scale
            for i,D in enumerate([isqrt(isqrt(q)),isqrt(q)//4,isqrt(q)]):
                a = separation(y,scale,D)
                err = D*(q*q+scale//(q*q)+1)
                hits[i] += a>err and (a-err)**2*q>scale**2
        q,r = r,q+r
    print(bits,count,hits)


if __name__=='__main__':
    test(1024)
