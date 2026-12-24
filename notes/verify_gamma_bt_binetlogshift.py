"""Check shifted integer forms with certified Arb intervals and rational controls."""
from flint import arb, ctx
from math import gcd
from fractions import Fraction


def nearest(z):
    n = (z+arb(1)/2).floor().unique_fmpz()
    assert n is not None
    return int(n)


def convergents(x):
    p,r,q,s = 0,1,1,0
    while True:
        a = int(x.floor().unique_fmpz())
        p,r,q,s = r,p+a*r,s,q+a*s
        yield r,s
        x = 1/(x-a)


def last(x,limit):
    prev = None
    for a,q in convergents(x):
        if q>limit:
            return prev
        prev = a,q


def run():
    ctx.prec = 4096
    alpha,x = arb(2).log(),arb.const_euler()
    hits,controls = 0,0
    for g,(A,Q) in enumerate(convergents(alpha),1):
        if g>200:
            break
        if Q<4*g:
            continue
        assert gcd(A,Q)==1 and abs(Q*alpha-A)*Q<1
        B,L = 16*g*Q,Q//(2*g)
        p,q = last(x,B)
        m,l = last(alpha*q,L)
        eps,delta = q*x-p,l*q*alpha-m
        assert abs(eps)*(B+1)<=1 and abs(delta)*(L+1)<=1
        if eps*delta>0:
            l,m,delta = -l,-m,-delta
        b = (-m*pow(p,-1,q))%q or q
        if q<11*g*g and abs(eps)*B*(L+1)>=2:
            j = int(((-delta/eps-b)/q).ceil().unique_fmpz())
            b += max(j,0)*q
        assert 1<=b<=B and 1<=abs(l)<=L and (b*p+m)%q==0
        y = b*x+l*alpha
        assert abs(y-nearest(y))*4*g*Q<1
        hits += 1
        if g<=16:
            for v in range(1,g+1):
                for j in range(1,L+1):
                    z = v*j*alpha
                    assert abs(z-nearest(z))*2*Q>=1
                controls += 1
    print("gamma hits",hits,"rational denominator checks",controls)


def drift():
    # Independent exact arithmetic near x=p/q. Force the crossing step.
    count = 0
    for q in range(1,19):
        for p in range(1,q+1):
            if gcd(p,q)!=1:
                continue
            for sign in (-1,1):
                B,L = 4096,32
                e = Fraction(sign*2,B*(L+1))
                for m in range(q):
                    delta = Fraction(-sign,L+1)
                    b0 = (-m*pow(p,-1,q))%q or q
                    last_b = B-(B-b0)%q
                    b = B//2+(b0-B//2)%q
                    assert last_b>B-q and b<=last_b and abs(delta+b*e)<=q*abs(e)
                    assert (b*p+m)%q==0
                    count += 1
    print("exact boundary checks",count)


if __name__=="__main__":
    run()
    drift()
