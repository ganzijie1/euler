from collections import Counter
from fractions import Fraction as Q
from math import comb,gcd,lcm
from flint import fmpq,arb,ctx
from check_gamma_residue_closure import add,Z,R,check
from check_gamma_residue_band import make


def val2(q):
    if not q:
        return 10**9
    a,b=q.numerator,q.denominator
    return (a & -a).bit_length()-(b & -b).bit_length()


def correct(y,M,k=3):
    d=5+3*k+sum(val2(Q(j)) for j in range(1,k+1))
    l=max(-val2(y),4+(9*k+1).bit_length())
    m=1<<(l+2)
    i=((m//2-1)*pow(3,-1,m))%m
    while i<M or i%3!=1:
        i+=m
    weights=[(-1)**j*comb(k,j) for j in range(k+1)]
    P=Counter()
    for j,w in enumerate(weights):
        add(P,w,R(i+3*j,3))
    z=check(P)
    assert val2(z)==-l
    mod=1<<(l+d)
    def red(v):
        v=v*(1<<l)
        return v.numerator*pow(v.denominator,-1,mod)%mod
    b=red(y)*pow(red(z),-1,mod)%mod
    if b>mod//2:
        b-=mod
    P=Counter({n:b*c for n,c in P.items()})
    u=y-b*z
    assert val2(u)>=d
    q=2*M+1
    q+=(3-q)%8
    base=Q(32,21)
    step=abs(base*sum(Q(w,q+8*j) for j,w in enumerate(weights)))
    positions=[(q,step)]
    L=1
    target=u/step
    while L%target.denominator:
        q+=8
        z=positions[-1][1]*Q(q-8,q+8*k)
        L=lcm(L,(z/step).denominator)
        positions.append((q,z))
    t=target*L
    assert t.denominator==1
    m=t.numerator
    g=L
    radices=[]
    for q,z in positions:
        v=z/step*L
        assert v.denominator==1
        h=gcd(g,v.numerator)
        radices.append((q,v.numerator,h,g//h))
        g=h
    assert g==1
    for q,v,h,r in reversed(radices[1:]):
        c=m//h*pow(v//h,-1,r)%r
        if c>r//2:
            c-=r
        m-=c*v
        assert m%(r*h)==0
        if c:
            for j,w in enumerate(weights):
                add(P,c*w,Z(q+8*j))
    assert m%L==0
    for j,w in enumerate(weights):
        add(P,(m//L)*w,Z(positions[0][0]+8*j))
    P={n:c for n,c in P.items() if c}
    assert min(P)>=M and sum(P.values())==0
    assert check(P)==y
    return P


if __name__=='__main__':
    ctx.prec=128
    for l,s,a in [(5,6,3),(6,26,15),(7,142,82),(8,246,142)]:
        P=make(l)
        y=a+Q(s,2)*check(P,2)
        correction=correct(y,2**l)
        final=Counter()
        add(final,s//2,P)
        add(final,-1,correction)
        assert check(final,s)==-a
        assert sum(final.values())==0
        print(2**l,len(correction),min(correction),max(correction),s,a,float(s*arb.const_euler()-a))
