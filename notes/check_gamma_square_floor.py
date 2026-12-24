from math import gcd
from flint import arb, ctx, fmpq

ctx.prec=160

def harmonic(m):
    return fmpq.harmonic(m)

def jump(n):
    base=n*(2*harmonic(n)-harmonic(n*n))
    lo=int(base.floor())
    hi=int((base+fmpq(1,n)).floor())
    assert hi-lo in (0,1)
    c=n*n*(arb.const_euler()-arb(base)/n+arb(1)/n)
    assert arb(2)/3-arb(1)/(10*n*n)<c<arb(2)/3
    return hi-lo,hi-1

def run(limit):
    hits={n:a for n in range(2,limit+1) for b,a in [jump(n)] if b}
    print('hits',hits)
    print('primitive',[n for n,a in hits.items() if gcd(n,a)==1])
    for n,a in hits.items():
        if 2*n in hits:
            assert hits[2*n]==2*a
        elif 2*n<=limit:
            err=abs(n*(n*arb.const_euler()-a))
            assert arb(1)/12<=err<arb(2)/3
            print('exit',n,a,err)

if __name__=='__main__':
    run(250)
