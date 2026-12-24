"""Produce exact integer certificates at dyadic scales using rational harmonic sums."""
from flint import fmpz_mat, fmpq
from math import isqrt, gcd
from verify_gamma_harmonic_reciprocal_short import coefficients


def solve(t,j):
    V=2**(16*t)
    U=2**(33*t)
    T=(U*V)**2
    a,g=coefficients(32*t+8)
    h=g**j
    basis=fmpz_mat([[V,0,a.p*T//a.q],[0,U,h.p*T//h.q],[0,0,-T]])
    reduced,change=basis.lll(transform=True)
    assert abs(change.det())==1 and reduced==change*basis
    assert sum(x*x for x in reduced.tolist()[0])<=9*T
    u,v,w=map(int,change.tolist()[0])
    if u<0:
        u,v,w=-u,-v,-w
    assert gcd(u,v,w)==1
    err=u*a+v*h-w
    assert 4*V<u<=3*U and abs(v)<=3*V and abs(err)*U*V<=4
    if not u>abs(v)>0 or not err:
        return None
    L=isqrt(int(err.q//abs(err.p*u)))
    n=u*L
    s=1 if err>0 else -1
    assert n>=8
    a2,g2=coefficients((n-1).bit_length())
    d=abs(L*(u*a2+v*g2**j-w)-fmpq(s,n))
    assert d.p**16*n**19<d.q**16
    def valid(i):
        if ((u*i-1).bit_length()!=(n-1).bit_length()):
            return False
        error=abs(i*(u*a2+v*g2**j-w)-fmpq(s,u*i))
        return error.p**16*(u*i)**19<error.q**16
    step=1
    while valid(L+step):
        step*=2
    assert s*(u*a2+v*g2**j-w)>0
    L2=L+step//2
    for i in [L,L2]:
        err2=abs(i*(u*a2+v*g2**j-w)-fmpq(s,u*i))
        assert err2.p**16*(u*L2)**19<err2.q**16
    return (n.bit_length(),L.bit_length(),L2-L+1),(u,v,w)


if __name__=='__main__':
    previous={}
    count=0
    for t in (1,2,3,4,5,6,8,10,12,16,20,24,32):
        for j in (1,2):
            result,row=solve(t,j)
            if (t-1,j) in previous:
                u,v,w=row
                x,y,z=previous[t-1,j]
                assert u*y!=x*v or v*z!=y*w
                count+=1
            previous[t,j]=row
            print(t,j,result,flush=True)
    print('adjacent',count)
