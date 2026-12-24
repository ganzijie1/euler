from flint import arb,ctx,fmpq
from math import comb
from check_gamma_cotangent import coefficients


def check(n):
    cs=list(coefficients(1,2*n))
    approx=(2*arb.pi()).log()-1
    for j in range(1,2*n+1):
        coeff=sum((2**(k+1))*cs[k-2]*sum((-1)**l*comb(k+l-1,l) for l in range(j-k+1))
                  for k in range(2,j+1))
        if j%2:
            assert arb(coeff).contains(0)
        else:
            v=(1-arb(2)**(-j-1))*arb(j+1).zeta()-1
            approx-=coeff*v
            if j in (10,20,40,80,160):
                gap=coeff/4-fmpq.harmonic(j)-fmpq(1,2*j+2)-arb.const_euler()+arb.pi().log()
                print(j//2,float(approx-arb.const_euler()),float(gap))
    assert abs(approx-arb.const_euler())<arb('1e-68')


if __name__=='__main__':
    ctx.prec=1800
    check(80)
