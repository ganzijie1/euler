"""Exact integer comparisons for the two-scale prime argument."""
from math import factorial
from flint import fmpq_poly as Poly, fmpq as Q


def sign(a,b):
    # a+b sqrt(2)
    if b<0:
        return -sign(-a,-b)
    if a>=0:
        return int(a+b>0)
    return 1 if 2*b*b>a*a else -1


def valuation(i,p):
    n=0
    while i%p==0:
        i//=p
        n+=1
    return n


def check_scales(p):
    vals=[0]
    s=0
    for i in range(1,p*4+1):
        t=valuation(i,p)
        s+=t
        vals.append(-s-t)
    count=0
    for b in range(25,48):
        for a in range(24,49):
            best=p if a<=b else 1
            for i in range(1,4*p+1):
                if i==best:
                    continue
                diff=vals[i]-vals[best]
                assert sign(4*a*(i-best)+p*(2*b+1)*diff,2*diff)>0,(a,b,p,i)
                count+=1
    return count


def series(d,limit):
    coeff=[Q(0)]*(limit+1)
    for j in range(1,limit//d+1):
        coeff[d*j]=Q((-1)**(j-1),j*factorial(j))
    return Poly(coeff)


def check_tie(p):
    # a=24,b=25. U and V^3 have equal first sorting key.
    # Choose a small regular coefficient w^26. Its first term dominates
    # all terms involving the regular series at indices >=p.
    limit=75*p+26
    f,g,h,k=[series(j,limit) for j in range(24,28)]
    u=25*f-24*g
    v=26*g-25*h
    a=27*h-26*k
    val=((u+v**3)*a)[limit]*p**6
    assert val.q%p and (val.p+26**3*27*val.q)%p==0
    limit=24*p
    val=(u+v**3*a)[limit]*p**2
    assert val.q%p and (val.p+25*val.q)%p==0


if __name__=='__main__':
    print(sum(check_scales(p) for p in [127,251,503]),'comparisons')
    for p in [127,131,137]:
        check_tie(p)
    print('6 tied-weight coefficient checks')
