"""Rigorous scan of closest square multiples of exp(gamma-r)."""
from flint import arb,ctx


def scan(r,limit):
    scale = 1<<128
    z = int(((arb.const_euler()-r).exp()*scale).floor().unique_fmpz())
    best = None
    events = []
    for n in range(100,limit+1):
        square = n*n
        value = z*square
        m = (value+scale//2)//scale
        distance = abs(value-scale*m)
        assert square<distance<scale//2-square
        if best is None or (distance+square)*square < best[0]:
            best = ((distance-square)*square,n,m)
        else:
            assert (distance-square)*square>best[0]+2*best[1]**4
        if (distance+square)*n<scale:
            events.append(n)
        else:
            assert (distance-square)*n>scale
    print(str(r),best[1:],best[0]/scale,len(events),events[-5:])


if __name__=='__main__':
    ctx.prec = 256
    for r in (0,arb(1)/2,1):
        scan(r,1000000)
