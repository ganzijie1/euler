from verify_gamma_bernoulli_oddrational import gram


def check(n,s,a):
    inv=gram(n,True)
    u=inv[0,0]*s*s+2*inv[0,1]*s*a+inv[1,1]*a*a
    v=inv[2,0]*s+inv[2,1]*a
    w=inv[2,2]
    center=-v/w
    q=(center-s)/4
    nearest=s+4*((2*int(q.p)+int(q.q))//(2*int(q.q)))
    loss=w*(nearest-center)**2
    minimum=u-v*v/w
    assert minimum+loss==u+2*v*nearest+w*nearest**2
    assert abs(nearest-center)<=2
    print(n,nearest,round(float(nearest-center),6),float(loss/minimum),float(n**8*w),flush=True)


if __name__=='__main__':
    for n in (39,51,63,75,99,123):
        check(n,26,15)
