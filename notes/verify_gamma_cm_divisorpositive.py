"""Compute the rational moment matrices without the Euler constant."""
from flint import fmpq as Q,fmpq_mat as Mat,arb,ctx
from math import comb,factorial
def H(n):
    return sum(Q(1,j) for j in range(1,n+1))
def test(L,k):
    M=10*L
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
    for r in range(1,m+1):
        G=Mat([[U[i+j+2] for i in range(r)] for j in range(r)])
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
    print(L,B,'exact',V.q.bit_length(),-float(error.log()/arb(2).log()),
          'grid',W.q.bit_length(),-float(diff.log()/arb(2).log()),
          'factorial',Y.q.bit_length(),-float((arb(Y)-arb.const_euler()).log()/arb(2).log()),flush=True)
if __name__=='__main__':
    for L in (3,5,7,9,11,13,15):
        test(L,(L*L).bit_length()+1)
