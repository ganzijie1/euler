from verify_gamma_cm_divisorlayers import powers,moments,upper,H,show,moment,v2
from math import comb
from flint import ctx
def test(pair,L):
    ctx.prec=2048
    D=6*L+8
    w={}
    def value(r):
        if r not in w:
            w[r]=upper(moments(pair,L,14,r))
        return w[r]
    z=value(D)
    c=(H(D)-H(2*L-1))/2
    for j in range(2*L,D+1):
        a=1
        while a*j<=D:
            a*=2
        r=a*j
        delta=value(r)-value(r-1)
        assert delta>0,(L,r)
        z+=(r-a)*delta
        c+=(r-a)*H(1)/(2*r)
    assert c*2==D-2*L+1
    assert int(z.q).bit_count()==1
    raw=show(z)
    l=(L+1)//2+2
    d0=6*l+8
    def e(r):
        return 15*r-2*v2(comb(r-1,2*l-2))
    rmax=2*D+1
    while e(rmax)<z.q.bit_length()-1:
        rmax+=1
    for r in range(rmax,d0-1,-1):
        y=moment(pair[1],32768,r,l,l-1)
        assert y.q==1<<e(r) and y>0
        m=1<<(e(r)-e(r-1)) if r>d0 else 2
        u=z*(1<<e(r))
        assert u.q==1
        z+=((int(r==d0)-int(u.p))*pow(int(y.p),-1,m)%m)*y
    assert z.q==1<<e(d0)
    print(L,show(value(D)),raw,show(z),flush=True)
if __name__=='__main__':
    pair=powers(32768,250)
    for L in (11,13,15,17):
        test(pair,L)
