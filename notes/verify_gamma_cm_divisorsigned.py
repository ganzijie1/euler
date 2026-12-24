from verify_gamma_cm_divisorlayers import powers, moment, H
from verify_gamma_cm_divisorinterval import interval
from math import gcd
from flint import fmpq as Q

def test(pair,L,lo,hi):
    l=(L+1)//2+2
    d=6*L+8
    c=(H(d)-H(2*L-1))/2
    odd=int(c.q)
    odd//=odd&-odd
    c=Q(int(c.p)*pow(int(c.q)//odd,-1,odd)%odd,odd)
    g=0
    for i in range(2*l,8*L+1):
        y=moment(pair[1],32768,i,l,l-1)
        g=gcd(g,int(y.p))
    assert g==1
    best=None
    for e in range(0,15*2*l+1):
        scale=odd<<e
        assert (hi-lo)*scale<1
        a=(lo-c)*(1<<e)
        b=(hi-c)*(1<<e)
        m=int(a.p//a.q)
        for t in [m-1,m,m+1,m+2]:
            z=c+Q(t,1<<e)
            if z.q!=scale:
                continue
            delta=max(lo-z,z-hi)*scale
            if best is None or delta<best[0]:
                best=delta,e
    print('odd part',odd,'best',float(best[0]),best[1],'through',e)
    assert best[0]>1

if __name__=='__main__':
    pair=powers(32768,277)
    lo,hi=interval(pair,35,14,33)
    for L in [11,13,15,17]:
        test(pair,L,lo,hi)
