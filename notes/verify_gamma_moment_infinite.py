from flint import fmpz_poly as Poly,fmpz,fmpq,arb,ctx
from math import factorial as fac


def v3(t):
    a=0
    while t%3==0:
        a+=1
        t//=3
    return a


def test(N):
    ctx.prec=120
    t=Poly([0,1])
    a,b=Poly([1]),t
    m=[0]
    q=fmpq(1)
    for k in range(1,N+1):
        q*=fmpq(4**k,4**k-1)
        m.append(q*(fac(k-1)+2*fac(2*k+1)-2*fac(2*k-1)))
    for i in range(1,2*N):
        a,b=b,t*b-i*i*a
        if i%2:
            n=(i+1)//2
            z=-2-sum(b[2*j]*m[j] for j in range(1,n+1))/b[0]
            if n<=10 or n%20==0:
                print(n,z.q.bit_length(),v3(z.q),n+v3(b[0]),(arb.const_euler()-arb(z)).str(6))


if __name__=='__main__':
    test(120)
