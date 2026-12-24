"""Bounds for the three-output problem from certified real intervals."""
from math import factorial, isqrt
from flint import arb, ctx, fmpz, fmpz_mat


def nearest(value):
    n = (value+arb("0.5")).floor().unique_fmpz()
    if n is None:
        raise ArithmeticError("increase precision")
    return n


def bound(n):
    fac = fmpz(factorial(n))
    X = fac**2
    S = fmpz(1)
    for j in reversed(range(1,n)):
        S = 1-j*S
    assert abs(S)<fac
    ctx.prec = 10*fac.bit_length()+256
    scale = 1 << int((2*arb(n).sqrt()/arb(2).log()).floor().unique_fmpz())
    step = X*fac**3
    inv_e = arb(-1).exp()
    gompertz = -arb(-1).ei()/inv_e
    eta = arb.const_euler()+inv_e*(gompertz-S)
    mat = fmpz_mat([[step//X,nearest(step*scale*(gompertz-S)),nearest(step*fac*eta)],
                    [0,-step*scale*fac,nearest(-step*fac*fac*inv_e)],
                    [0,0,-step*fac]])
    red, change = mat.lll(transform=True)
    assert change*mat==red and abs(change.det())==1
    gram = red*red.transpose()
    prev = fmpz(1)
    gs = []
    for i in range(1,4):
        det = fmpz_mat([[gram[j,k] for k in range(i)] for j in range(i)]).det()
        gs.append(isqrt(int(det//prev))//int(step))
        prev = det
    # The first and second coordinates bound the rounding error of the third.
    lower = min(gs)//2
    assert scale <= fac and 10*X<=step
    return lower, scale, gram[0,0],step


if __name__ == "__main__":
    for n in (25,50,100,200,400,800):
        low,scale,length,step = bound(n)
        print(n,low,round(float(arb(low)/arb(scale)**(arb(1)/3)),4),
              round(float(arb(length).sqrt()/step/arb(scale)**(arb(1)/3)),4),flush=True)
