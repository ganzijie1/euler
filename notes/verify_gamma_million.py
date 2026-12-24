"""Finite rational exclusion using a ball and a verified unimodular pair."""
from flint import fmpz, arb, ctx
from time import perf_counter
import sys


def product(m,n):
    a,b,c,d=m
    e,f,g,h=n
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def reduce_pair(x,y,drop):
    # Unimodular compression on leading bits. Only the resulting inequalities
    # in certify() are used as evidence.
    cutoff=x.bit_length()-drop
    if drop<=450:
        a,b,c,d=1,0,0,1
        while y and x.bit_length()>cutoff:
            q,r=divmod(x,y)
            x,y=y,r
            a,b,c,d=c,d,a-q*c,b-q*d
        return a,b,c,d
    shift=max(0,x.bit_length()-drop-100)
    m=reduce_pair(x>>shift,y>>shift,drop//2)
    a,b,c,d=m
    u,v=a*x+b*y,c*x+d*y
    if v<=0 or u<v:
        raise ArithmeticError('insufficient guard digits')
    left=u.bit_length()-cutoff
    if left<=0:
        return m
    shift=max(0,u.bit_length()-2*left-100)
    n=reduce_pair(u>>shift,v>>shift,left)
    return product(n,m)


def certify(digits, source=None):
    q0=fmpz(10)**digits
    bits=2*q0.bit_length()+400
    ctx.prec=bits+150
    t=perf_counter()
    s=fmpz(1)<<bits
    if source is None:
        h=(arb.const_euler()*s).floor().unique_fmpz()
        assert h is not None
    else:
        h=source(bits)
    print('interval',bits,round(perf_counter()-t,3),flush=True)
    m=reduce_pair(s,h,q0.bit_length()+100)
    pairs=[]
    for a,b in [m[:2],m[2:]]:
        pairs.append((-a,b) if b>0 else (a,-b))
    pairs.sort(key=lambda pair: pair[0]*s-pair[1]*h)
    (a,b),(c,d)=pairs
    assert b>0 and d>0
    assert a*s<b*h and (h+1)*d<c*s
    assert b*c-a*d==1
    assert b+d>q0
    print('denominator bits',b.bit_length(),d.bit_length(),(b+d).bit_length())
    print('gap bits',(b*h-a*s).bit_length(),(c*s-(h+1)*d).bit_length(),flush=True)
    print('residues mod 1000000007',[int(j%1000000007) for j in (h,a,b,c,d)])
    print('verified >10^',digits,round(perf_counter()-t,3),flush=True)


if __name__=='__main__':
    certify(int(sys.argv[1]) if len(sys.argv)>1 else 1000000)
