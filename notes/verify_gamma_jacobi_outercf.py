"""Finite exclusion by a rational approximation to the normalized coefficient."""
from math import prod,comb
from sympy import primerange
from flint import arb,ctx


def excluded(p):
    h,d=12*p//100,29*p//100
    C=comb(p+d-1,d)
    inner=prod(primerange(p-h+1,p))
    outer=list(primerange(p+1,p+d))
    Q=prod(outer)
    r=(-sum(C//q for q in outer))%Q
    ctx.prec=6*p+200
    K=int((arb(366*p)/1000).exp().upper().ceil().unique_fmpz())
    M=(p-2*h-d+1)*K//inner
    if not M:
        return True
    x=(C*arb.const_euler()-r)*inner/Q
    scale=1<<(3*p)
    u=int((x*scale).floor().unique_fmpz())
    assert abs(x*scale-u)<1
    a,b=u%scale,scale
    v,w=1,0
    while a and abs(v)<=M:
        t=b//a
        a,b=b-t*a,a
        v,w=w-t*v,v
    num=min(b,scale-b)-M
    return num*Q*comb(p,h)>K*scale


if __name__=="__main__":
    for x,y in [(250,500),(500,1000),(1000,2000),(2000,4000)]:
        ps=list(primerange(x,y))
        print(x,y,sum(excluded(p) for p in ps),len(ps))
