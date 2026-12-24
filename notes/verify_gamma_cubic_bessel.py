from flint import arb, ctx, fmpz, fmpq
from math import lcm


def test(x):
    ctx.prec = 10*x + 140
    t = fmpz(1)
    A = fmpz(1)
    B = fmpz(0)
    harmonic = 0
    D = lcm(*range(1,4*x+1))
    for n in range(1,4*x+1):
        harmonic += D//n
        t *= x**3
        A = n**3*A+t
        B = n**3*B+t*harmonic
    ratio = fmpq(B,D*A)
    error = arb(ratio) - arb.const_euler()-arb(x).log()
    scaled = error * (arb(9*x)/2).exp() * 3/(4*arb.pi())
    wave = (3*arb(3).sqrt()*x/2+arb.pi()/3).sin()
    assert abs(scaled-wave) < arb(1)/x
    assert abs(scaled)>0
    print(x,ratio.q.bit_length(),float(scaled),float(wave),float(x*(scaled-wave)))


if __name__=="__main__":
    for j in range(1,12):
        test(2**j)
