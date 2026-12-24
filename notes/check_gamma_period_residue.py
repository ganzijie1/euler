"""Simultaneous residue bounds from a certified prefix of Euler's constant."""
import verify_gamma_million_bessel as bess
from flint import fmpz


def integer_block(n):
    k=(2*n+15).bit_length()
    m=1<<k
    bess.prec=10**10  # no trimming for these finite checks
    q,_,_,s,t=bess.block(1,4*m+1,2*k)
    a,b=bess.logpart(0,m)
    den=3*a*fmpz(9)**(m-1)
    return ((t*den-2*k*b*(s+q))*(1<<(3*n+8))//((s+q)*den))%(1<<(2*n+8))


def minimum(h, modulus, limit):
    """Convergent giving the least absolute remainder with bounded multiplier."""
    a,b=modulus,h%modulus
    u,v=0,1
    while b:
        t,r=divmod(a,b)
        next_v=u+t*v
        if next_v>limit:
            break
        a,b=b,r
        u,v=v,next_v
    assert 1<=v<=limit
    assert (v*h)%modulus in (b,(-b)%modulus)
    return b,v


def check(bits=24600):
    for n in range(1,7):
        scale=1<<n
        for a in range(scale**2):
            direct=min(min(j*a%(scale**2),-j*a%(scale**2)) for j in range(1,scale+1))
            assert minimum(a,scale**2,scale)[0]==direct
    h=bess.source(bits)
    previous=None
    count=links=0
    longest=run=0
    for n in range(1,513):
        k=1<<n
        m=256*k*k
        a=integer_block(n)
        full=h>>(bits-3*n-8)
        assert (full-a)%m in (0,1,m-1)
        rho,j=minimum(int(a),m,k)
        if 6*(rho-k)>256*k:
            count+=1
            previous=None
            run=0
            continue
        run+=1
        longest=max(longest,run)
        p=(full*j+m//2)//m
        if previous is not None:
            p0,j0=previous
            assert p*j0==2*p0*j
            links+=1
        previous=p,j
    print('n=1..512: success, adjacent failures, longest failure run',count,links,longest)
    for n in [8,16,32,64,128,256,512,1024,2048,4096,8192]:
        k=1<<n
        m=k*k*256
        a=(h>>(bits-3*n-8))%m
        separate=integer_block(n)
        assert (a-separate)%m in (0,1,m-1)
        rho,j=minimum(int(separate),m,k)
        certified=6*(rho-k)>256*k
        print(n,certified,rho*10**6//(256*k),j.bit_length(),rho%1000000007)


if __name__=='__main__':
    check()
