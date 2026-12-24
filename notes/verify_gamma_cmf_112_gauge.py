from flint import arb,ctx,fmpz,fmpq
from math import isqrt
def check(n):
    ctx.prec=200+8*isqrt(n)
    D=fmpz(1)
    for j in range(1,2*n+1):
        D=D.lcm(j)
    h=[fmpz(0)]
    for j in range(1,2*n+1):
        h.append(h[-1]+D//j)
    P=[fmpz(0) for i in range(3)]
    Q=P[:]
    w=fmpz(1)
    for i in range(n,-1,-1):
        r=2*h[i]+h[n+i]-2*h[n-i]
        for l,(v,v1) in enumerate(((1,0),(i,1),(i*i-n,2*i))):
            P[l]+=w*(r*v-D*v1)
            Q[l]+=w*v
        if i:
            w=w*(i*i*(n+i))//((n-i+1)**2)
    E=[(arb(fmpq(p,q*D))-arb.const_euler())*(4*arb(n).sqrt()).exp()/(2*arb.pi())
       for p,q in zip(P,Q)]
    assert E[0]>0 and E[1]<0
    print(n,*[round(float(x),8) for x in E])
for n in [25,100,400,1600,6400]:
    check(n)
