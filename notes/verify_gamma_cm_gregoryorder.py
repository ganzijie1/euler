from flint import fmpz_poly,fmpq_series,fmpq,ctx,arb
from sympy import primerange
from math import prod
x=fmpz_poly([0,1])
def run(N,k,bound):
    n=N-1
    ctx.cap=N
    ctx.prec=N+100
    B=fmpq_series([fmpq(1,i+1) for i in range(N)]).inv()
    def S(P):
        assert P.degree()<=N
        Q=fmpq_series((P//x)(1-x).coeffs())*B
        return sum(Q[i]/i for i in range(1,N))
    def res(y,p,j):
        y*=p**j
        return int(y.numerator)*pow(int(y.denominator),-1,p)%p
    h=(N//8).bit_length()-1
    D=x-2**k
    P=D*(D(1)+(-h*D(1)-D.derivative()(1))*(x-1))
    E=sum(v*x**(2**(h+i)) for i,v in enumerate(P))
    a=max(1,(N//3-bound)//2)|1
    weights=[3**k-2**k,1-3**k,2**k-1]
    def U(r):
        H=x**a*(1-x)**r
        return sum(w*H(x**b) for b,w in enumerate(weights,1))
    rows=[]
    for p in primerange(n//(k+1)+1,n//k+1):
        u=n-k*p
        if not 2<u<p-k-1:continue
        for j in range(k,0,-1):
            T=n-j*(p-1)
            if T<=bound:rows.append((T,p,j))
    old=[]
    s=S(E)
    for T,p,j in sorted(rows):
        r=T
        while sum(w*pow(b,r,p) for b,w in enumerate(weights,1))%p==0:r-=1
        V=U(r)*prod(q for t,q,i in old if t>=r)
        v=S(V)
        assert res(v,p,j)
        c=-res(s,p,j)*pow(res(v,p,j),-1,p)%p
        E+=V*c
        s+=v*c
        assert all(res(s,q,i)==0 for t,q,i in old+[(T,p,j)])
        old.append((T,p,j))
    Z=U(bound+2-bound%2)
    assert S(E)==s and S(Z)>0
    assert all(res(s+S(Z),q,i)==0 for t,q,i in old)
    print(N,k,bound,len(rows),len(set(p for t,p,j in rows)),min(j for t,p,j in rows),s.denominator.bit_length(),(E(1)*arb.const_euler()+s).str(6),flush=True)
if __name__=='__main__':
    run(480,5,125)
    run(720,8,200)
    run(990,11,290)
