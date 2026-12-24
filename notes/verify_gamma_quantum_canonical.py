from verify_gamma_quantum_mirror import *
from sympy import bernoulli

def reduce_rat(a,mod):
    t=Fraction(a)
    return (t.numerator*pow(t.denominator,-1,mod))%mod

def canonical(p,K):
    mod=p**K
    h=Fraction(0)
    for j in range(1,3*K):
        bj=Fraction(bernoulli(j,0))
        h+=(-1)**(j-1)*Fraction(12**j,j)*(1+Fraction(1,5**j))*bj
    s=reduce_rat(h,mod)
    return 60*sum(reduce_rat(Fraction(s**i,factorial(i)),mod) for i in range(2*K))%mod

x=Series([0,1])
delta=x
for i in range(1,N+1):
    delta*=(1-x**i)**24
E4=Series([1]+[240*sum(j**3 for j in range(1,i+1) if i%j==0) for i in range(1,N+2)])
U=(delta/E4**3).reversion()
for p,c0,a in [(2,4,4),(3,-3,2)]:
    K=90
    c=canonical(p,K)
    print(p,c%p**10,c)
    for C in [c0,c]:
        r=Series([Z[j]*C**(j-1) for j in range(1,N+2)])
        G=(x*r)(U)
        print([(i,valuation(G[i+1],p)) for i in range(1,N+1) if i in [p**j for j in range(12)]])
        print([min(valuation(G[i+1],p) for i in range(k,k+16)) for k in range(1,N,16)])
        if C==c0:
            assert all(valuation(G[i+1],p)==a+1 for i in [p**j for j in range(2,10)] if i<=N)
