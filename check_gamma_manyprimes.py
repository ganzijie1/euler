from flint import fmpq, arb, ctx
from math import gcd, prod


def val(a,p):
    a = abs(int(a))
    assert a
    v = 0
    while a%p == 0:
        v+=1
        a//=p
    return v


def verify(factors):
    n = prod(p**j for p,j in factors.items())
    P = prod(factors)
    phi = prod(p-1 for p in factors)
    c = fmpq(phi,P)
    u = {}
    total = fmpq(0)
    for a in range(1,n+1):
        if gcd(a,P)==1:
            total += fmpq(1,a)
        if n%a==0 and (n//a in factors or a==n):
            u[a] = total
    result = u[n]
    k = fmpq(1)
    for p,j in factors.items():
        t = j+fmpq(1,p-1)
        result -= t*(u[n]-u[n//p])
        k += t*(p**2-1)
        assert val(u[n].p,p) >= 2*j
    result /= c
    for p,j in factors.items():
        assert val(result.p,p)-val(result.q,p) >= 2*j-1-val(phi,p)-max(val(r-1,p) for r in factors)
    pred = -prod(1-p for p in factors)*k/(12*c*n**2)
    ratio = (arb(result)-arb.const_euler())/arb(pred)
    assert ratio > 0
    print(n,round(float(ratio),7),round(float(arb(result.q).log()/n),7),flush=True)


if __name__=='__main__':
    ctx.prec = 160
    for factors in [{5:2},{5:3},{7:4},{5:2,7:2},{5:3,7:2},{5:2,11:2},{5:2,7:3}]:
        verify(factors)
