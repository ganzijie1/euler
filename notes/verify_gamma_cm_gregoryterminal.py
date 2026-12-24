from flint import fmpq_series,fmpq,fmpz_poly,ctx,arb
from math import gcd,lcm
x=fmpz_poly([0,1])
def data(N):
    n=N-1
    ctx.cap=N
    A=fmpq_series([fmpq(1,i+1) for i in range(N)])
    Y=fmpq_series([fmpq(1,i) for i in range(n,0,-1)])
    T=(Y/A).coeffs()[::-1]
    assert len(T)==N
    D=[1]*(N+1)
    b=[0]*N
    for i in range(n,-1,-1):
        D[i]=lcm(D[i+1],int(T[i].denominator))
        b[i]=D[i]//D[i+1]
    return T,D,b
def run(N,J,d0):
    n=N-1
    T,D,b=data(N)
    ctx.prec=N*2
    def val(F):
        return sum(T[i]*v for i,v in enumerate((F//x)(1-x)) if v)
    L=b[0]
    h=(N//4).bit_length()-1
    P=L*((h+1)*x**(2**h)-h*x**(2**(h+1)))
    s=val(P)
    for r in range(1,n-d0+1):
        assert D[r]%int(s.denominator)==0
        a=N//3 if r<=J else ((n-r)//2)|1
        U=x**a*(1-x)**r
        if r<=J:
            U-=U(x**2)
        v=val(U)
        if r>J: assert v>0
        if r==n-d0:
            s+=v
            P+=U
            break
        g=gcd(1-2**r,b[r]) if r<=J else 1
        z=int(D[r]*v)
        assert gcd(z,b[r])==g
        q=b[r]//g
        c=-int(D[r]*s)*pow(z//g,-1,q)%q
        P=P*g+U*c
        s=s*g+v*c
        L*=g
        if r==J: early=arb.const_euler()*L+s
    assert s==val(P) and P(1)==L
    print(N,J,d0,L.bit_length(),D[n-d0].bit_length(),s.denominator.bit_length(),early.str(5),(arb.const_euler()*L+s).str(5),flush=True)
if __name__=='__main__':
    for n in [120,240,480,720]:run(n,n//8,n//12)
