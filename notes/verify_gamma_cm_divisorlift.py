"""Compute the rational moment matrices without the Euler constant."""
from flint import fmpq as Q,fmpq_mat as Mat,arb,ctx
from math import comb,factorial
def H(n):
    return sum(Q(1,j) for j in range(1,n+1))
def test(L,k,negative_control=False):
    M=(1<<(6*L-1).bit_length())-2*L
    m=(L-1)//2
    B=2**k
    C=2*L*comb(2*L+M,M)
    D=[0]*(2*B)
    for i in range(1,2*B):
        for j in range(i,2*B,i):
            D[j]+=1
    def block(T):
        V=[C*(-1)**i*comb(M,i)*T**(M-i) for i in range(M+1)]
        W=[0]*(2*L+M)
        dd=D[:T]
        for i in range(1,T):
            u=dd[i]
            for t in range(len(W)):
                W[t]+=u
                u*=i
        out=[]
        for j in range(2*m+1):
            start=2*L-1-2*j
            out.append(Q(sum(v*w for v,w in zip(V,W[start:])),T**(M+2*L)))
            V=[v*i*i*(i-1)**2 for i,v in enumerate(V,start)]
        return out
    U=[(k+1)*x-k*y for x,y in zip(block(B),block(2*B))]
    U[0]+=H(2*L+M)-H(2*L-1)
    ctx.prec=256+L*40
    last=arb(U[0])/2-arb.const_euler()
    for r in [m]:
        G=Mat([[U[i+j+2] for i in range(r)] for j in range(r)])
        if negative_control:
            assert G.det()<0
            print('negative control',L,k)
            return
        assert G.det()>0
        b=Mat([[U[i+1]] for i in range(r)])
        V=(U[0]-(b.transpose()*G.solve(b))[0,0])/2
        error=arb(V)-arb.const_euler()
        assert 0<error<last
        last=error
    scale=L**L
    scale=1<<scale.bit_length()
    co=[1]+[0]*m
    for j in range(1,m+1):
        a=1/((2*arb.pi())**4*j**2)
        for t in range(j,0,-1):
            co[t]-=a*co[t-1]
    q=[Q(1)]+[Q(int((x*scale+Q(1,2)).floor().unique_fmpz()),scale) for x in co[1:]]
    W=sum(x*y*U[i+j] for i,x in enumerate(q) for j,y in enumerate(q))/2
    assert W>=V
    diff=arb(W)-arb.const_euler()
    def grid(j):
        return scale*factorial(2*j)**2
    g=[Q(1)]+[Q(int((x*grid(j)+Q(1,2)).floor().unique_fmpz()),grid(j)) for j,x in enumerate(co[1:],1)]
    Y=sum(x*y*U[i+j] for i,x in enumerate(g) for j,y in enumerate(g))/2
    assert Y>=V
    # Ignore the rational harmonic shift in the quadratic congruence
    T=2*B
    from math import isqrt
    assert ((isqrt(T)+1)//2)%2
    a=k&-k
    d=M+2*L
    def entry(i,j):
        y=U[i+j]
        if i+j==0:
            y-=H(d)-H(2*L-1)
        x=y*T**d/(C*a*factorial(2*i)**2*factorial(2*j)**2)
        assert x.q==1
        return int(x.p)
    t=m//2*2
    u=[scale]+[int((x*grid(i)+Q(1,2)).floor().unique_fmpz()) for i,x in enumerate(co[1:],1)]
    for i in range(1,m+1):
        u[i]+=int(i==1)-(u[i]%2)
    r=u[t]
    u[t]=0
    a1=sum(u[i]*entry(t,i) for i in range(m+1))
    a2=entry(t,t)
    a0=sum(u[i]*u[j]*entry(i,j) for i in range(m+1) for j in range(m+1))
    assert a1%2==1 and a2%4==0 and a0%2==0
    def evalf(x): return a0+2*a1*x+a2*x*x
    P=scale.bit_length()-1
    J=min(2*P,(factorial(2*t)**2).bit_length()-1)
    x=0
    for i in range(J-1):
        if (evalf(x)>>(i+1))&1:
            x+=1<<i
    if not (evalf(x)>>J)&1:
        x+=1<<(J-1)
    x+=((r-x+(1<<(J-1)))>>J)<<J
    assert evalf(x)%(2<<J)==1<<J
    u[t]=x
    q=[Q(v,grid(i)) for i,v in enumerate(u)]
    Z=sum(x*y*U[i+j] for i,x in enumerate(q) for j,y in enumerate(q))/2
    assert Z>=V
    def show(w):
        return (w.q.bit_length(),round(-float((arb(w)-arb.const_euler()).log()/arb(2).log()),1))
    print(L,k,d,J,'normal',show(Y),'lift',show(Z),flush=True)
if __name__=='__main__':
    test(17,10,True)
    for L,k in [(11,10),(13,10),(15,10),(17,14)]:
        test(L,k)
