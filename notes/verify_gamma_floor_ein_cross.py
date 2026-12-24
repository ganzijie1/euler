"""Enclose the distance of the predicted crossing to the nearest integer."""
from flint import arb,ctx


def verify(first,last):
    width = 80
    ctx.prec = last+width+100
    digits = (arb(1).exp()*arb(2)**(last+width)).floor().unique_fmpz()
    assert digits is not None
    bits = bin(int(digits))[4:]
    assert len(bits)==last+width
    ctx.prec = 120
    radius = arb(2)**(-width)
    log2 = arb(2).log()
    e = arb(1).exp()
    c = -(2*arb.pi()*e).log()/2-(1-1/e).log()
    worst = arb(1)
    best_scaled = arb(1)
    for k in range(first,last+1):
        x = int(bits[k:k+width],2)*radius+k*log2/2-(1+arb(k)/2).log()+c
        integer = (x+arb(1)/2).floor().unique_fmpz()
        assert integer is not None
        gap = abs(x-integer)-radius
        error = 1000*k*k*arb(2)**(-k)
        assert gap>error
        if gap<worst:
            worst,index=gap,k
        if error/gap>best_scaled-1:
            best_scaled,worst_index=1+error/gap,k
    print(first,last,'minimum distance',index,worst.str(12),'largest ratio',worst_index,(best_scaled-1).str(12))


if __name__=='__main__':
    verify(60,1000000)
