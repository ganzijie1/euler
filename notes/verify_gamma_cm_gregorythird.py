from flint import fmpz_poly,fmpq_series,fmpq,ctx,arb
from sympy import primerange,factorint,isprime
from collections import Counter
from math import prod
x=fmpz_poly([0,1])
def run(N,horizon):
    ctx.cap=N
    ctx.prec=N+100
    B=fmpq_series([fmpq(1,i+1) for i in range(N)]).inv()
    def S(P):
        assert P.degree()<=N
        Q=fmpq_series((P//x)(1-x).coeffs())*B
        return sum(Q[i]/i for i in range(1,N))
    def res(P,p):
        y=p*S(P)
        return int(y.numerator)*pow(int(y.denominator),-1,p)%p
    h=(N//16).bit_length()-1
    b=2**h
    E=sum(v*x**(b*2**k) for k,v in enumerate((x-2)**2*(1+(2-h)*(x-1))))
    a=max(1,(N//3-horizon)//2)|1
    def U(r):
        H=x**a*(1-x)**r
        return H-2*H(x**2)+H(x**3)
    old=[]
    for p in reversed(list(primerange(N-horizon,N-1))):
        R=N-p
        r=R
        while (1-2*2**r+3**r)%p==0: r-=1
        assert r>=max(2,R-2)
        if r!=R: print('back',p,R,r,flush=True)
        V=U(r)*prod(q for q in old if N-q>=r)
        E+=V*((-res(E,p)*pow(res(V,p),-1,p))%p)
        old.append(p)
    L=prod(p for p in (N,N-1) if isprime(p))
    sums=[]
    for P in (L*E,L*(E+U(horizon+2-horizon%2))):
        assert P(1)==L and P.derivative()(1)==0
        for k in (0,1):
            c=Counter()
            for a0,v in enumerate(P):
                if v:
                    for p0,e in factorint(a0).items(): c[p0]+=int(v)*e*a0**k
            assert not any(c.values())
        y=S(P)
        assert all(y.denominator%p for p in primerange(N-horizon,N+1))
        print(N,L,len(old),y.denominator.bit_length(),(L*arb.const_euler()+y).str(6),flush=True)
        sums.append(y)
    assert sums[0]<sums[1]
if __name__=='__main__':
    run(83,22)
    run(410,104)
    run(408,120)
