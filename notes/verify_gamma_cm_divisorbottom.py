from verify_gamma_cm_divisorlayers import powers, v2, upper, moments, show, moment
from math import comb, isqrt
from flint import ctx
def test(pair,L,k,h):
    ctx.prec=2048
    T=2<<k
    assert ((isqrt(T)+1)//2)%2
    D=6*L+4*h
    l=(L+1)//2+2
    j=l-1
    d0=2*l
    d1=8*L
    W=upper(moments(pair,L,k,D))
    Z=W
    def e(d):
        return d*(k+1)-2*v2(comb(d-1,2*j))
    evens=0
    for d in range(d1,d0-1,-1):
        Y=moment(pair[1],T,d,l,j)
        assert Y.q==1<<e(d)
        Y=abs(Y)
        evens+=int(e(d)<d*(k+1))
        r=Z*(1<<e(d))
        assert r.q%2,(L,d,v2(int(Z.q)),e(d))
        mod=1<<(e(d)-e(d-1)) if d>d0 else 2
        b=((0 if d>d0 else 1)-int(r.p)*pow(int(r.q),-1,mod))*pow(int(Y.p),-1,mod)%mod
        if d==d0 and not b:
            b=2
        Z+=b*Y
    assert v2(int(Z.q))==e(d0)
    assert (int(Z.q)>>e(d0))==(int(W.q)>>v2(int(W.q)))
    assert (Z-W)*Z.q>=pair[1][1]*(2*l-1)**2
    print(L,k,h,evens,show(W),show(Z),flush=True)

if __name__=='__main__':
    pair=powers(32768,160)
    for L in [11,13,15,17]:
        test(pair,L,14,2)


