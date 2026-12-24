"""Certify the closest mixed forms by integer arithmetic with rigorous input intervals."""
from bisect import bisect_left
from math import comb
from flint import fmpq as Q
from verify_gamma_sondow_parity import base


def fixed(bits=180):
    D=1<<bits
    m=128
    g=base(m)
    err=Q(2*m.bit_length(),m*comb(2*m-1,m))
    log=sum(Q(2,(2*j+1)*3**(2*j+1)) for j in range(80))
    tail=Q(9,4*(2*80+1)*3**(2*80+1))
    def point(a,epsilon):
        x=int((D*a).floor())
        assert x<=D*a<D*(a+epsilon)<x+1
        return x
    return D,point(g,err),point(log,tail)


def nearest(H,Q0,D,G,L):
    # Both signs of t, positive C. The overall sign remains free.
    residues=sorted(((t*Q0*L)%D,t) for t in range(-H,H+1) if t)
    vals=[z for z,t in residues]
    eps=H*(1+Q0)
    assert min(b-a for a,b in zip(vals,vals[1:]+[D+vals[0]]))>4*eps
    best=second=D
    for c in range(1,H+1):
        k=bisect_left(vals,(-c*G)%D)
        for pos in [k-1,k%len(vals)]:
            t=residues[pos][1]
            y=c*G+t*Q0*L
            a=(y+D//2)//D
            r=y-a*D
            if abs(r)<best:
                second=best
                best=abs(r)
                sign=1 if r>=0 else -1
                triple=(sign*c,sign*t,sign*a)
            elif abs(r)<second:
                second=abs(r)
    assert best>eps and second-best>2*eps
    assert (best-eps)*H**6>=D and (best+eps)*H**2<=D
    return triple,best/D


if __name__=='__main__':
    D,G,L=fixed()
    for j in range(3,17):
        H=2**j
        assert min(min(c*G%D,-c*G%D) for c in range(1,H+1))>D//H**2+H
        for q in [H,H*2**((5*j+1)//2)]:
            triple,err=nearest(H,q,D,G,L)
            print(j,q,triple,format(err,'.8g'),flush=True)
