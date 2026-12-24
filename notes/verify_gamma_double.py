"""Rational arithmetic for the scaled double-pole interpolation."""
from flint import fmpq as Q, fmpq_poly as Poly
import mpmath as mp


def interpolant(k,nodes,four=False):
    M=2**k
    levels=[(1,2*k),(2,2-3*k),(4,k-1)]
    if four:
        levels=[(1,-2*k-4),(2,7*k+12),(4,-7*k-9),(8,2*k+2)]
    H=[Q(0)]
    HH=[Q(0)]
    for i in range(1,levels[-1][0]*M+1):
        H.append(H[-1]+Q(1,i))
        HH.append(HH[-1]+Q(1,i*i))
    def U(i):
        return H[i]-Q(1,2*i)
    def B(i):
        return HH[i-1]+Q(1,i)+Q(1,2*i*i)
    simple=sum(w*U(M*l) for l,w in levels)
    vals=[Q(a**3,2)*sum(w*l*B(a*l) for l,w in levels) for a in nodes]
    xs=[Q(1,a*a) for a in nodes]
    P=Poly()
    base=Poly([1])
    for x,y in zip(xs,vals):
        P+=base*((y-P(x))/base(x))
        base*=Poly([-x,1])
    assert all(P(x)==y for x,y in zip(xs,vals))
    return simple-P.integral()(Q(1,M*M))


def report(k,nodes,four=False):
    val=interpolant(k,nodes,four)
    num,den=map(int,(val.numer(),val.denom()))
    mp.mp.dps=100+10*k*len(nodes)
    err=mp.euler-mp.mpf(num)/den
    if four:
        err=-err
    assert err>0
    return tuple(round(float(x),2) for x in (-mp.log(err,2),mp.log(den,2),
                    (den&-den).bit_length()-1,mp.log(err*den,2)))


if __name__=='__main__':
    for k in range(2,9):
        M=2**k
        print(M,report(k,list(range(1,M+1))),report(k,list(range(M//2+1,M+1))),flush=True)
