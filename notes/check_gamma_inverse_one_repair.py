from fractions import Fraction as F
from math import comb
from sympy import primerange
from flint import arb, ctx
from mpmath import mp
from check_gamma_inverse_one import construct


def harmonic(d):
    w=construct(d**3,d)
    s=F()
    acc=F()
    for x in range(1,max(w)+1):
        s+=F(1,x)
        if x in w:
            acc+=w[x]*(s-F(1,2*x))
    return acc


def mod(x,p):
    return x.numerator*pow(x.denominator,-1,p)%p


def layer(q,d):
    b=(q-1)//2
    D=(4*b)//5
    ell=D-2*d+2
    assert ell>=0
    a=b-D
    r=2*ell-ell.bit_count()
    return F((-1)**D*4**D*comb(2*a,a),2**(3*d+r)*q*comb(2*b,b)*comb(b,a))


def run(d):
    start=harmonic(d)
    v=start
    mp.dps=140
    def error(x):
        return mp.euler-mp.mpf(x.numerator)/x.denominator
    ctx.prec=600
    scale=2**500
    bottom=F(int((arb.const_euler()*scale).floor().unique_fmpz()),scale)
    top=bottom+F(1,scale)
    assert start<bottom or start>top
    budget=min(abs(start-bottom),abs(start-top))/2
    best=start
    cutoff=0
    layers=0
    steps=0
    N=16*d**3
    sieve={}
    for p in primerange(3,N):
        q=p
        while q<N:
            if q>5*d+4:
                sieve[q]=p
            q*=p
    for q,p in sorted(sieve.items(),reverse=True):
        if v.denominator%q:
            continue
        u=layer(q,d)
        digit=(-mod(q*v,p)*pow(mod(q*u,p),-1,p))%p
        v+=(digit if 2*digit<p else digit-p)*u
        layers+=1
        assert v.denominator%q
        if abs(v-start)<budget and v.denominator<best.denominator:
            best=v
            cutoff=q
            steps=layers
    digits=lambda x:int(mp.log10(x.denominator))+1
    assert best<bottom if start<bottom else best>top
    assert min(abs(best-bottom),abs(best-top))*best.denominator>1
    print(d,digits(start),digits(best),cutoff,steps,mp.nstr(error(best),9),mp.nstr(abs(error(best))*best.denominator,8), flush=True)
    if d==12:
        print(best,flush=True)
    return start,best,bottom,top


if __name__=='__main__':
    for d in (4,6,8,10,12):
        run(d)
