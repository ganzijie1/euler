from flint import fmpz_poly,fmpq_series,fmpq,ctx,arb
from sympy import primerange,factorint
from math import prod,comb
from collections import Counter
x=fmpz_poly([0,1])
def run(N,K,width):
    ctx.cap=N
    ctx.prec=N+100
    B=fmpq_series([fmpq(1,i+1) for i in range(N)]).inv()
    def S(P):
        assert P.degree()<=N
        Q=fmpq_series((P//x)(1-x).coeffs())*B
        return sum(Q[i]/i for i in range(1,N))
    def res(y,p,k):
        y*=p**k
        return int(y.numerator)*pow(int(y.denominator),-1,p**k)%p**k
    h=(N//2**(K+3)).bit_length()-1
    D=prod(x-2**j for j in range(1,K+1))
    P=D*(D(1)+(-h*D(1)-D.derivative()(1))*(x-1))
    E=sum(v*x**(2**(h+i)) for i,v in enumerate(P))
    a=max(1,(N//(K+2)-width)//2)|1
    def U(r):
        H=x**a*(1-x)**r
        return sum((-1)**j*comb(K+1,j)*H(x**(j+1)) for j in range(K+2))
    pairs=sorted((N-1-k*(p-1),k,int(p)) for k in range(1,K+1) for p in primerange((N-width+k-1)//k,N//k+1))
    old=[]
    scale=1
    s=S(E)
    for R,k,p in pairs:
        r=R
        while r>K and sum((-1)**j*comb(K+1,j)*pow(j+1,r,p) for j in range(K+2))%p==0: r-=1
        if r<=K or R<=2*K+1:
            scale*=p**k
            continue
        V=U(r)*prod(q**(i-1+int(t>=r)) for t,i,q in old)
        v=S(V)
        if res(v,p,k)%p==0:
            scale*=p**k
            continue
        c=-res(s,p,k)*pow(res(v,p,k),-1,p**k)%p**k
        E+=V*c
        s+=v*c
        assert all(s.denominator%q for t,i,q in old+[(R,k,p)])
        old.append((R,k,p))
    L=scale*int(P(1))
    r=width+K+2-(width+K)%2
    sums=[]
    for F in (scale*E,scale*(E+U(r)*prod(q**(i-1) for _,i,q in old))):
        assert F(1)==L
        for k in range(K+1):
            if k: assert sum(int(v)*a0**k for a0,v in enumerate(F))==0
            c=Counter()
            for a0,v in enumerate(F):
                if v:
                    for p0,e in factorint(a0).items(): c[p0]+=int(v)*e*a0**k
            if k==0: assert not any(c.values())
        y=S(F)
        assert all(y.denominator%p for _,_,p in pairs)
        print(N,K,width,len(pairs),len(old),len(old)-len(set(t for t,i,q in old)),L,y.denominator.bit_length(),(L*arb.const_euler()+y).str(6),flush=True)
        sums.append(y)
    assert sums[0]<sums[1]
if __name__=='__main__':
    run(480,2,40)
    run(600,3,40)
    run(840,4,50)
