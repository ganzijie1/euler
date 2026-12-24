"""Enclose the Bernstein moments and reduce both rational bounds exactly."""
from flint import fmpq as Q, arb, ctx
from math import comb, gcd, isqrt, lcm
def test(N):
    ctx.prec=3*N+256
    s=isqrt(N)
    s-=(N-s)%2
    a=(N-s)//2
    H=Q(0)
    f=[]
    for j in range(s+1):
        f.append(arb.const_euler()-arb(H)+arb(j+1).log())
        H+=Q(1,j+1)
    d=[(N+1)*comb(N,a+j) for j in range(s+1)]
    D=lcm(*d)
    assert D%d[0]==0
    L=sum(D//t for t in d)
    num=0
    for j in range(s+1):
        b=d[j]*comb(s,j)*sum((-1)**i*comb(s-j,i)*f[i+j] for i in range(s-j+1))
        t=int(b.floor().unique_fmpz())
        assert t<b and b<t+1
        num+=t*(D//d[j])
    assert num<D*arb.const_euler() and D*arb.const_euler()<num+L
    print(N,s,D.bit_length(),L.bit_length(),gcd(num,D).bit_length(),gcd(num+L,D).bit_length(),flush=True)
if __name__=='__main__':
    for n in (32,64,128,256,512,1024,2048,4096,8192):
        test(n)
