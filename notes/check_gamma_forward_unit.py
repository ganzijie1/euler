from math import lcm,prod
from flint import fmpq as Q, fmpq_poly as P, arb, ctx
from sympy import primerange, factorint
E=P([0,1])
u=E-1


def power(p,K):
    a=1
    while a<K:
        a*=p
    return a


def rnd(P0):
    return P([(x+Q(1,2)).floor() for x in P0.coeffs()])


def move(F,s,t):
    return F(E**s)-F(E**t)


def compressed(F,n,K,L):
    assert F(1)==0 and not F.truncate(n)
    G=F.right_shift(n)(E+1)
    log=P([0]+[(-1)**(j-1)*(L//j) for j in range(1,K)])
    a=P()
    for j in range(K-1):
        x=G[j+1]/L
        a+=P([x]).left_shift(j)
        G-=log.left_shift(j)*x
    assert not G.truncate(K)
    Z=log(u)*rnd(a(u))+u**K*rnd(G.right_shift(K)(u))
    return F-Z.left_shift(n)


def make_X(K,W,L):
    primes=list(primerange(2,K+1))
    mods={p:p**K*power(p,K+1)//p for p in primes}
    total=prod(mods.values())
    m,n=power(2,K), power(3,K)
    h,l=factorint(m)[2],factorint(n)[3]
    D=m*n
    X=E**D-h*(E**(2*D)-E**D)-l*(E**(3*D)-E**D)
    for p in primes:
        P0=power(p,K+1)//p
        q=P0 if P0*(p-1)>=K else P0*p
        assert q<=2*K
        v=total//mods[p]
        b=v*pow(v,-1,mods[p])
        T=m if p!=2 else n
        A=D//T
        U=q*((T+q-1)//q)
        for i,w in enumerate(W.coeffs()):
            a=K+((i*pow(T,-1,q)-K)%q)
            F=compressed(b*w*(E**T-E**U),T,K,L)
            X+=move(F,a,A)
        F=compressed(b*(E**D-E**(A*U)),D,K,L)
        X+=h*move(F,2,1)+l*move(F,3,1)
    assert X(1)==1 and L%X.denom()==0
    logs={}
    for i,x in enumerate(X.coeffs()):
        if x:
            for p,e in factorint(i).items():
                logs[p]=logs.get(p,0)+e*x
    assert not any(logs.values())
    return X


def check(k):
    K=2*k
    L=lcm(*range(1,K+1))
    W0=P([Q((-1)**i,i+1) for i in range(K)])
    W=W0(u)
    V=P([1])
    for i in range(1,K):
        V-=P([(W0*V)[i]]).left_shift(i)
    X=make_X(K,W,L)
    assert not X.truncate(K*K)
    v=V(u)*X.right_shift(K*K)
    q,rem=divmod(v,u**K)
    assert rem.denom()==1
    B=(rnd(q)*u**K+rem).left_shift(K*K)
    assert B(1)==1 and B.denom()==1
    G,err=divmod(L*(X-W*B),u**K)
    assert not err and G.denom()==1
    alpha={}
    for p in primerange(2,K+1):
        P0=power(p,K+1)//p
        j=K//P0*P0
        alpha[j]=alpha.get(j,0)+(j//P0)*pow(L//P0,-1,P0)
    m=sum(a*(L//j) for j,a in alpha.items())
    assert (m-1)%L==0
    alpha[K]=alpha.get(K,0)-K*((m-1)//L)
    C={j:P() for j in range(k,K+1)}
    C[K]=B
    for j,a in alpha.items():
        z=(-1)**(j-1)*a*u**(K-j+1)*G
        C[j]+=z
        C[j-1]-=z
    assert sum((x for x in C.values()),P())==B
    assert sum((W0.truncate(j)(u)*x for j,x in C.items()),P())==X
    A,H=Q(0),Q(0)
    for i in range(1,B.degree()+1):
        A+=H*B[i]
        H+=Q(1,i)
    ctx.prec=1024
    err=arb.const_euler()-arb(A)
    assert abs(err)>0
    print(K,B.degree(),int(A.denominator).bit_length(),float(err),flush=True)
    return A,B,X,G


if __name__=='__main__':
    for k in [2,3,4,5,6,8,10]:
        check(k)
