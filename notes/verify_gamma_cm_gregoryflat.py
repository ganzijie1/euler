from flint import fmpz_poly as Poly,fmpq_series,fmpq,ctx,arb
from sympy import factorint,primerange
from collections import Counter
x=Poly([0,1])
def check(m,qs,K):
    N=2*m*m
    delta=Poly([1])
    for q in qs: delta*=Poly([1]*q)
    M=int(delta(1))
    R=delta*(x-1)**(K+1)
    G=x**m*delta
    H=G(x+1)-M
    B=sum((-H)**j*M**(K-j) for j in range(K+1)).truncate(K+1)
    F=(G*B(x-1))(x**m)
    b=2**(m.bit_length()-1)
    weights=Counter()
    for a,v in enumerate(F):
        if v:
            for r in (m,a//m):
                for j in range(b,2*b): weights[j]+=int(v)*(m.bit_length()-1)
                for j in range(b,r): weights[j]+=int(v)
    inv=(1-R*int(R[0]))//x
    for j,w in weights.items():
        h=m*m//j
        V=x**h*(inv**h%R)
        F-=w*(V(x**(j+1))-V(x**j))
    W=x**m*R
    j=m+3
    ctx.cap=N
    ctx.prec=N*2
    A=fmpq_series([fmpq(1,i+1) for i in range(N)])
    sums=[]
    for U in (F,F+W(x**(j+2))-W(x**j)):
        assert U.degree()<=N and U[0]==0
        assert not (U%delta) and not ((U-M**(K+1))%((x-1)**(K+1)))
        counts=Counter()
        for i,v in enumerate(U):
            if v:
                for p,e in factorint(i).items(): counts[p]+=int(v)*e
        assert not any(counts.values())
        Q=fmpq_series((U//x)(1-x).coeffs())/A
        S=sum(Q[i]/i for i in range(1,N))
        sums.append(S)
        D=S.denominator
        band=[p for p in primerange(N//2+2,N)]
        assert all(D%(p*p) for p in band)
        print(N,qs,K,D.bit_length(),sum(not D%p for p in band),len(band),(M**(K+1)*arb.const_euler()+S).str(5),flush=True)
    assert sums[0]>sums[1]
if __name__=='__main__':
    check(13,[2],1)
    check(23,[2,3],2)
    check(31,[4,3],3)
