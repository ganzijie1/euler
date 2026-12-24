from flint import fmpz_poly,fmpq_series,fmpq,ctx,arb
from sympy import primerange
from collections import defaultdict
from math import prod
x=fmpz_poly([0,1])
def run(N,d):
    n=N-1
    ctx.cap=N
    ctx.prec=N+100
    B=fmpq_series([fmpq(1,i+1) for i in range(N)]).inv()
    def S(P):
        assert P.degree()<=N
        Q=fmpq_series((P//x)(1-x).coeffs())*B
        return sum(Q[i]/i for i in range(1,N))
    h=(N//16).bit_length()-1
    P=(x-2)**2*(1+(2-h)*(x-1))
    E=sum(v*x**(2**(h+i)) for i,v in enumerate(P))
    a=max(1,(N//2-d)//2)|1
    def U(r):
        H=x**a*(1-x)**r
        return H-H(x**2)
    rows=defaultdict(list)
    for p in primerange(3,N//3):
        candidates=[]
        i=n
        e=0
        while p**e<=n:
            i=n//p**e*p**e
            candidates.append((i+(p-1)*e,i,e))
            e+=1
        (w,i,e),nextbest=sorted(candidates,reverse=True)[:2]
        if w==nextbest[0] or i<=d or pow(2,w,p)==1:continue
        for r in range(w%(p-1),d+1,p-1):
            j=(w-r)//(p-1)
            rows[r].append((p,j,i,e))
    s=S(E)
    before=s.denominator.bit_length()
    for r,cases in sorted(rows.items()):
        b=0
        M=1
        V=U(r)
        v=S(V)
        for p,j,i,e in cases:
            def reduce(y):
                z=y*p**j
                return int(z.numerator)*pow(int(z.denominator),-1,p)%p
            diag=(-1)**(j-e)*(1-2**r)*pow(i//p**e,-1,p)%p
            assert reduce(v)==diag and diag
            b+=M*((-reduce(s)-b*diag)*pow(M*diag,-1,p)%p)
            M*=p
        b-=M*(2*b>M)
        s+=b*v
        E+=b*V
    assert S(E)==s and E(1)==1
    extra=S(U(d+2-d%2))
    assert extra>0
    for cases in rows.values():
        for p,j,i,e in cases:
            for y in (s,s+extra):
                assert int((p**(j-1)*y).denominator)%p
    print(N,d,len(rows),sum(map(len,rows.values())),before,s.denominator.bit_length(),(arb.const_euler()+s).str(6),flush=True)
if __name__=='__main__':
    for N in [80,180,360,540]:
        run(N,N*2//5)
