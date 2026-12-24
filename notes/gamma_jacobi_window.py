"""Construct central Jacobi vectors with two prescribed residues at a prime."""
from fractions import Fraction as Q
from math import comb, lcm, prod, log
from sympy import primerange


def construct(p, active):
    h = (p-3)//8
    assert h >= 1
    targets = [0]*(p+1)
    if active:
        k = ((p-h)//2).bit_length()-1
        targets[2**k-1] = k+1
        targets[2**(k+1)-1] = -k
    else:
        targets[p] = 1
        targets[(p-1)//2] = -1
    poles = sorted({Q(j) for j in range(h)} | {Q(j,2) for j in range(h)})
    vals = {t:Q(0) for t in poles}
    for j in range(h):
        value = sum(Q(z,i+j+1) for i,z in enumerate(targets) if z)
        vals[Q(j)] = 2*value if not j else value + vals[Q(j,2)]/2
    nodes = list(range(h+1,h+2+len(poles)))
    lead = Q(0) if active else Q(-1)
    residue = {t:prod(-t-u for u in nodes)/prod(v-t for v in poles if t!=v)
               for t in poles}
    c = list(map(Q, targets))
    for u in nodes:
        term = lead-sum(vals[t]*residue[t]/(t+u) for t in poles)
        b = term*prod(u+t for t in poles)/prod(u-v for v in nodes if u!=v)
        c[2*u-1] += b
        c[u-1] -= b
    assert sum(c)==int(active)
    assert all(sum(v/(i+j+1) for i,v in enumerate(c))==0 for j in range(h))
    for ell in primerange(2,p+2):
        assert sum(sum(c[d-1::d]) for k in range(1,(p+1).bit_length()+1)
                   if (d:=ell**k)<=p+1)==0
    r = [sum(c[i]*comb(j,i)/comb(p,i) for i in range(j+1))
         for j in range(p+1)]
    a = sum((r[p]-r[j])/(p-j) for j in range(p))
    scale = lcm(p,a.denominator,*(x.denominator for x in r))
    assert scale%(p*p)!=0
    w = [(-1)**m*sum(comb(i,m)*r[p-i]*scale for i in range(m,p+1))
         for m in range(p+1)]
    assert all(v.denominator==1 for v in w)
    assert not any(w[:h]+w[p-h+1:])
    assert sum(w)==scale*int(active)
    assert a*scale%p == (scale//p)*int(not active)%p
    return scale, max(map(abs,w)), a*scale


if __name__=='__main__':
    for p in primerange(11,140):
        ab = [construct(p,active) for active in (False,True)]
        print(p,(p-3)//8,[(round(log(height)/p,3),int(a%p))
                           for scale,height,a in ab])
