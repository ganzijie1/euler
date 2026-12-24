from flint import arb,ctx,fmpq,fmpz
from math import prod
import mpmath as mp
mp.mp.dps=42

def check(n,c,d):
    k=len(c)+1-len(d)
    R=mp.root(mp.mpf(prod(c))/prod(d)*n**(k-1),k)
    ctx.prec=200+int(10*k*R)
    C=[n*a for a in c]
    D=[n*a for a in d]
    T=sorted(C)[1]
    H=[fmpq(0)]
    for j in range(1,max(C+D)+T+1):
        H.append(H[-1]+fmpq(1,j))
    w=fmpq(1)
    P=Q=fmpq(0)
    for i in range(min(C)+1):
        Q+=w
        P+=w*(k*H[i]+sum(H[b+i] for b in D)-sum(H[a-i] for a in C))
        if i<min(C):
            w*=fmpq(prod(a-i for a in C),(i+1)**k*prod(b+i+1 for b in D))
    for i in range(min(C)+1,T+1):
        v=fmpz.fac_ui(i-min(C)-1)*(-1)**(i-min(C))
        for a in C:
            v*=fmpz.fac_ui(a)
        den=fmpz.fac_ui(i)**k
        for a in sorted(C)[1:]:
            den*=fmpz.fac_ui(a-i)
        for b in D:
            v*=fmpz.fac_ui(b)
            den*=fmpz.fac_ui(b+i)
        P-=fmpq(v,den)
    err=arb(P/Q)-arb.const_euler()
    assert err.rel_accuracy_bits()>100
    e=mp.mpf(err.mid().str(34,radius=False))
    if k==2:
        print(n,c,d,'k2',float(e*mp.exp(4*R)/(2*mp.pi)))
        return
    def g(z,l):
        return sum(mp.loggamma(1+a)-mp.loggamma(1+a-z) for a in C)+sum(mp.loggamma(1+a)-mp.loggamma(1+a+z) for a in D)-k*mp.loggamma(1+z)+l*2j*mp.pi*z
    def dg(z,l):
        return sum(mp.digamma(1+a-z) for a in C)-sum(mp.digamma(1+a+z) for a in D)-k*mp.digamma(1+z)+l*2j*mp.pi
    def m2(z):
        return sum(mp.psi(1,1+a-z) for a in C)+sum(mp.psi(1,1+a+z) for a in D)+k*mp.psi(1,1+z)
    x=mp.findroot(lambda z:dg(z,0),R/2)
    y=mp.findroot(lambda z:dg(z,1),R*mp.exp(2j*mp.pi/k))
    amp=mp.exp(g(y,1)-g(x,0))*mp.sqrt(m2(x)/m2(y))
    actual=-e/(4*mp.pi*abs(amp))
    pred=amp.imag/abs(amp)
    print(n,c,d,round(float(actual),6),round(float(pred),6))
    assert abs(actual-pred)<.02
for n in [100,300]:
    for c,d in [([1,2],[1]),([1,1],[]),([1,2,2],[2]),([1,1,2],[]),([1,1,1,1],[])]:
        check(n,c,d)
