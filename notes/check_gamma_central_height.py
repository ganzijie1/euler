from math import prod
from flint import fmpq as Q, fmpq_poly as P, arb, ctx
from sympy import primerange,factorint
from check_gamma_central_log import weights,den
E=P([0,1])


def build(M,primes,reduce_edge=None):
    def power(j):
        t=0
        while j<M:
            t+=1
            j*=2
        return j,t
    B=prod(primes)
    a,h=power(1)
    X=B*E**a
    exp=B*h
    for p in primes:
        b,j=power(p)
        c,l=power(p*p)
        X+=(B//p)*(2*E**b-E**c-E**a)
        exp+=(B//p)*(2*j-l-h)
    X-=exp*(E**(2*a)-E**a)
    seed=X
    for p in primes:
        polys=prod((P([1]*q) for q in primes if q!=p),start=P([1]))
        residues=[-B//p]*p
        for j,x in enumerate(seed.coeffs()):
            residues[j%p]+=int(x)
        assert residues[0]==sum(residues)==0
        edges={}
        todo=[1]
        for b in todo:
            for s in range(2,p):
                t=1 if s==2 else 1<<(s.bit_length()-1)
                if t==s:
                    continue
                w=b*s*pow(t,-1,p)%p
                if w not in todo:
                    todo.append(w)
                    edges[w]=(b,s,t)
        assert len(todo)==p-1
        for v in todo[:0:-1]:
            b,s,t=edges[v]
            if not residues[v]:
                continue
            c=b*pow(t,-1,p)%p
            h=(M+t-1)//t
            if reduce_edge:
                F=reduce_edge(h,p,c)
                X-=residues[v]*(F(E**s)-F(E**t))
                residues[b]+=residues[v]
                continue
            G=E**((-h)%p)*P([1]*c)
            for q in primes:
                if q!=p:
                    G*=sum((E**((q*i)%p) for i in range(pow(q,-1,p))),P())
            G%=E**p-1
            F=(E-1)*polys*G*E**h
            X-=residues[v]*(F(E**s)-F(E**t))
            residues[b]+=residues[v]
    if not reduce_edge:
        for p in primes:
            assert not X%P([1]*p)
    assert X(1)==B and not X.truncate(M) and X.degree()<=4*M
    log={}
    for i,v in enumerate(X.coeffs()):
        if v:
            for p,b in factorint(i).items():
                log[p]=log.get(p,0)+int(v)*b
    assert not any(log.values())
    return X


def check(r,M,primes,reduce_edge=None):
    k=2*r+2
    X=build(M,primes,reduce_edge).right_shift(M)
    scale=prod(p**((k-1)//((p-1)*(p if p in primes else 1))) for p in primerange(2,k+1))
    X*=scale
    C,w=weights(r)
    W=P(w)/C
    V=P([1])
    W0=(W(E+1)).truncate(k)
    V0=((E+1)**r).truncate(k)
    for i in range(1,k):
        V+=P([V0[i]-(W0*V)[i]]).left_shift(i)
    V=V(E-1)
    U=(E-1)**k
    quotient,rem=divmod(V*X,U)
    assert rem.denom()==1
    B=rem+U*P([(v+Q(1,2)).floor() for v in quotient.coeffs()])
    J,err=divmod((-1)**r*C*den(r+1)*E*(X*E**r-W*B),U)
    assert not err and J.denom()==1
    D,w2=weights(r+1)
    assert E*W*(C*B-J)+P(w2)*J/D==C*X*E**(r+1)
    assert B(1)==X(1)
    H=Q(0)
    A=Q(0)
    for i in range(1,M+B.degree()+1):
        H+=Q(1,i)
        if i>=M:
            A+=C*B[i-M]*(H-Q(1,2*i))
    ctx.prec=1024
    S=C*B(1)
    error=arb(S)*arb.const_euler()-arb(A)
    assert abs(error)>0
    print(r,M,primes,'mass bits',int(S).bit_length(),'den bits',int(A.denominator).bit_length(),'error',float(error))


    return int(S),A,C

if __name__=='__main__':
    for r in [4,8,12,16]:
        check(r,256,[3,5,7,11])
    check(24,1024,[3,5,7,11,13,17,19])

