from flint import fmpq as Q, fmpq_poly as P, arb, ctx
from sympy import primerange, factorint
from math import prod, gcd, lcm, comb
from collections import defaultdict

def nodes(d,L,p):
    if not p:
        return list(range(L,L+2*d+1))
    h=0
    while p**h<=d:
        h+=1
    def get(j,k):
        power=p**j
        x=(L+power-1)//power
        out=[]
        while len(out)<k:
            if x%p:
                out.append(x*power)
            x+=1
        return out
    a=get(h,1)
    for r in range(1,h+1):
        k=min(p**r-p**(r-1),d+1-p**(r-1))
        for j in (h-r,h+r):
            a.extend(get(j,k))
    assert len(a)==2*d+1 and max(a)<=2*L
    return a

def weights(d,L,p):
    a=nodes(d,L,p)
    w={}
    for x in a:
        z=prod(P([-y,1]) for y in a if x!=y)
        w[x]=Q(x**d)*z[d]/z(x)
    b=lcm(*(int(v.denominator) for v in w.values()))
    assert not p or b%p
    return b,{x:int(b*y) for x,y in w.items()}

def exact(d,L):
    b,w=weights(d,L,0)
    for p in factorint(b):
        c,v=weights(d,L,p)
        g=gcd(b,c)
        s=pow(b//g,-1,c//g)
        t=(g-s*b)//c
        w={i:s*w.get(i,0)+t*v.get(i,0) for i in w.keys()|v.keys()}
        b=g
    assert b==1
    return w

def check(d,L):
    w=exact(d,L)
    pts=[L+i*(L//(5*d)) for i in range(5*d+1)]
    target=defaultdict(Q)
    for x in pts:
        poly=prod(P([-y,1]) for y in pts if y!=x)
        target[x]=Q(x**(4*d))*(poly[4*d]+Q(1,L**(d+2))*poly[3*d-2])/poly(x)
    initial=w.copy()
    raw=defaultdict(Q)
    for i in range(L,2*L-2*d):
        r=(initial.get(i,0)-target[i])/Q(i**d)-raw[i]
        for j in range(1,2*d+2):
            raw[i+j]+=r*(-1)**j*comb(2*d+1,j)
        v=int((r+Q(1,2)).floor())
        for j in range(2*d+2):
            n=i+j
            w[n]=w.get(n,0)-v*(-1)**j*comb(2*d+1,j)*n**d
    w={i:x for i,x in w.items() if x}
    h=(2*L-1).bit_length()
    b=2**h
    v={b:h+1,2*b:-h}
    for j in range(-d,d+1):
        assert sum(x*Q(i)**j for i,x in w.items())==int(j==0)
    assert sum(v.values())==1 and h*v[b]+(h+1)*v[2*b]==0
    # The convolution identity gives all the moments without expanding the large product.
    ctx.prec=500
    val=arb(0)
    N=L*L
    for j in range(d+2,4*d+1,2):
        W=sum(x*Q(L,i)**j for i,x in w.items())
        V=sum(x*Q(L,i)**j for i,x in v.items())
        val+=arb.bernoulli(j)*(2*W*V-W*W)/(j*N**j)
    size=sum(abs(x) for x in w.values())
    err=abs(arb.bernoulli(4*d+2))*size*(size+2*(2*h+1))/((4*d+2)*N**(4*d+2))
    lead=-arb.bernoulli(d+2)/((d+2)*N**(d+2))
    print(d,L,len(w),size.bit_length(),float(val/lead),float(err/abs(lead)),flush=True)
    assert val/lead>err/abs(lead)

if __name__=='__main__':
    for n,r in [(2,200),(4,1500),(6,5000)]:
        check(n,r)
