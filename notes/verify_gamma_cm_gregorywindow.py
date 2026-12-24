from flint import fmpq_series,fmpq_mat,fmpq,fmpz_poly,ctx
from sympy import factorint,primerange
from collections import Counter
from math import comb
x=fmpz_poly([0,1])
def run(m,K,J,N):
    ctx.cap=N
    A=fmpq_series([fmpq(1,i+1) for i in range(N)])
    B=A.inv()
    Z=B*B/(1-fmpq_series([0,1]))
    d=[Z[i] for i in range(J+1)]
    d.append(-J*sum(v/(i-1) for i,v in enumerate(d) if i!=1))
    U=A*A*fmpq_series(d)
    target=[sum((-1)**i*U[i]*sum((-1)**(i-a)*comb(i,a)*(a+1)**k for a in range(i+1)) for i in range(k+1)) for k in range(K+1)]
    rhs=[v/((m+1)*m**k-m*(m+1)**k) if k!=1 else 0 for k,v in enumerate(target)]
    T=fmpq_mat([[(m*(m+i))**k for i in range(K+1)] for k in range(K+1)])
    H,L=(T.inv()*fmpq_mat([[v] for v in rhs])).numer_denom()
    F=sum(H[i,0]*x**(m*(m+i)) for i in range(K+1))
    weights=Counter()
    b=2**(m.bit_length()-1)
    for r,w in [(m,(m+2)*L),(m+1,-m*L)]+[(m+i,H[i,0]) for i in range(K+1)]:
        for j in range(b,2*b): weights[j]+=int(w)*(m.bit_length()-1)
        for j in range(b,r): weights[j]+=int(w)
    for j,w in weights.items():
        h=m*m//j
        V=x**h*sum(comb(h+t-1,t)*(1-x)**t for t in range(K+1))
        F-=w*(V(x**(j+1))-V(x**j))
    E=(m+1)*F(x**m)-m*F(x**(m+1))
    W=x**(m*m)*(x-1)**(K+1)
    j=m+4-(m%2)
    sums=[]
    for P in [E,E+W(x**(j+4))-2*W(x**(j+2))+W(x**j)]:
        assert P.degree()<=N
        for k in range(K+1):
            assert sum(a**k*v for a,v in enumerate(P))==L*target[k]
        for r in (0,1):
            c=Counter()
            for a,v in enumerate(P):
                if v:
                    for p,e in factorint(a).items(): c[p]+=e*a**r*int(v)
            assert not any(c.values())
        Q=fmpq_series((P//x)(1-x).coeffs())*B
        S=sum(Q[i]/i for i in range(1,N))
        ps=list(primerange(N-K,N-J))
        assert ps and all(S.denominator%p for p in ps)
        sums.append(S)
        print(N,K,J,ps,L,S.denominator.bit_length(),flush=True)
    assert sums[0]>sums[1]
run(10,4,1,2006)
run(12,5,1,3465)
